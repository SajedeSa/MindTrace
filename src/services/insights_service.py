from datetime import date, datetime, timedelta
from typing import Any

from src.database import get_connection


def _parse_timestamp(value: str) -> datetime:
    """Parse SQLite or ISO-format timestamps."""
    return datetime.fromisoformat(value)


def _duration_seconds(started_at: str, ended_at: str) -> int:
    """Return a non-negative duration in seconds."""
    start = _parse_timestamp(started_at)
    end = _parse_timestamp(ended_at)
    return max(0, int((end - start).total_seconds()))


def _empty_distribution(values: tuple[str, ...]) -> dict[str, int]:
    return {value: 0 for value in values}


def get_task_insights() -> dict[str, Any]:
    """Return task totals, completion rate, and distributions."""
    with get_connection() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()[0]

        completed = connection.execute(
            "SELECT COUNT(*) FROM tasks WHERE status = 'done'"
        ).fetchone()[0]

        status_rows = connection.execute(
            """
            SELECT status, COUNT(*) AS count
            FROM tasks
            GROUP BY status
            """
        ).fetchall()

        priority_rows = connection.execute(
            """
            SELECT priority, COUNT(*) AS count
            FROM tasks
            GROUP BY priority
            """
        ).fetchall()

    statuses = _empty_distribution(("todo", "in_progress", "done"))
    priorities = _empty_distribution(("low", "medium", "high"))

    for row in status_rows:
        statuses[row["status"]] = row["count"]

    for row in priority_rows:
        priorities[row["priority"]] = row["count"]

    return {
        "total": total,
        "completed": completed,
        "completion_rate": (
            round(completed / total * 100, 1) if total else 0.0
        ),
        "status_distribution": statuses,
        "priority_distribution": priorities,
    }


def get_focus_insights() -> dict[str, Any]:
    """Return focus-session duration and interruption metrics."""
    with get_connection() as connection:
        sessions = connection.execute(
            """
            SELECT id, started_at, ended_at, interruption_count
            FROM focus_sessions
            ORDER BY started_at
            """
        ).fetchall()

    completed_sessions = [
        session for session in sessions if session["ended_at"] is not None
    ]
    active_sessions = [
        session for session in sessions if session["ended_at"] is None
    ]

    completed_durations = [
        _duration_seconds(session["started_at"], session["ended_at"])
        for session in completed_sessions
    ]

    total_focus_seconds = sum(completed_durations)
    total_interruptions = sum(
        session["interruption_count"] for session in sessions
    )

    active_elapsed_seconds = sum(
        max(
            0,
            int(
                (
                    datetime.now() - _parse_timestamp(session["started_at"])
                ).total_seconds()
            ),
        )
        for session in active_sessions
    )

    completed_count = len(completed_sessions)

    return {
        "total_sessions": len(sessions),
        "completed_sessions": completed_count,
        "active_sessions": len(active_sessions),
        "total_focus_seconds": total_focus_seconds,
        "average_session_seconds": (
            round(total_focus_seconds / completed_count)
            if completed_count
            else 0
        ),
        "total_interruptions": total_interruptions,
        "average_interruptions": (
            round(
                sum(
                    session["interruption_count"]
                    for session in completed_sessions
                )
                / completed_count,
                1,
            )
            if completed_count
            else 0.0
        ),
        "active_elapsed_seconds": active_elapsed_seconds,
    }


def get_decision_insights() -> dict[str, Any]:
    """Return decision-review metrics."""
    with get_connection() as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM decisions"
        ).fetchone()[0]

        reviewed = connection.execute(
            """
            SELECT COUNT(*)
            FROM decisions
            WHERE reviewed_at IS NOT NULL
            """
        ).fetchone()[0]

    return {
        "total": total,
        "reviewed": reviewed,
        "pending_review": total - reviewed,
        "review_rate": round(reviewed / total * 100, 1) if total else 0.0,
    }


def get_productivity_trends(days: int = 7) -> list[dict[str, Any]]:
    """
    Return daily task and focus metrics for the requested number of days.

    The date range includes today and the preceding days.
    Focus duration includes completed sessions only.
    """
    if isinstance(days, bool) or not isinstance(days, int) or days <= 0:
        raise ValueError("Days must be a positive integer.")

    today = date.today()
    first_day = today - timedelta(days=days - 1)

    daily_data = {
        (first_day + timedelta(days=offset)).isoformat(): {
            "date": (first_day + timedelta(days=offset)).isoformat(),
            "tasks_created": 0,
            "tasks_completed": 0,
            "focus_sessions": 0,
            "focus_seconds": 0,
            "interruptions": 0,
        }
        for offset in range(days)
    }

    with get_connection() as connection:
        created_tasks = connection.execute(
            """
            SELECT date(created_at) AS day, COUNT(*) AS count
            FROM tasks
            WHERE date(created_at) BETWEEN ? AND ?
            GROUP BY date(created_at)
            """,
            (first_day.isoformat(), today.isoformat()),
        ).fetchall()

        completed_tasks = connection.execute(
            """
            SELECT date(completed_at) AS day, COUNT(*) AS count
            FROM tasks
            WHERE completed_at IS NOT NULL
              AND date(completed_at) BETWEEN ? AND ?
            GROUP BY date(completed_at)
            """,
            (first_day.isoformat(), today.isoformat()),
        ).fetchall()

        focus_sessions = connection.execute(
            """
            SELECT started_at, ended_at, interruption_count
            FROM focus_sessions
            WHERE date(started_at) BETWEEN ? AND ?
            """,
            (first_day.isoformat(), today.isoformat()),
        ).fetchall()

    for row in created_tasks:
        if row["day"] in daily_data:
            daily_data[row["day"]]["tasks_created"] = row["count"]

    for row in completed_tasks:
        if row["day"] in daily_data:
            daily_data[row["day"]]["tasks_completed"] = row["count"]

    for session in focus_sessions:
        day_key = _parse_timestamp(session["started_at"]).date().isoformat()
        if day_key not in daily_data:
            continue

        daily_data[day_key]["focus_sessions"] += 1
        daily_data[day_key]["interruptions"] += session["interruption_count"]

        if session["ended_at"] is not None:
            daily_data[day_key]["focus_seconds"] += _duration_seconds(
                session["started_at"],
                session["ended_at"],
            )

    return list(daily_data.values())