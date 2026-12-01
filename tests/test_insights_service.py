from datetime import date, timedelta

import pytest

from src.database import get_connection, init_db
from src.services.insights_service import (
    get_task_insights,
    get_focus_insights,
    get_decision_insights,
    get_productivity_trends,
)


@pytest.fixture
def insights_db(tmp_path, monkeypatch):
    test_db = tmp_path / "test_insights.db"
    monkeypatch.setattr("src.database.DB_PATH", test_db)
    init_db()
    return test_db


def test_empty_database_returns_zero_metrics(insights_db):
    tasks = get_task_insights()
    focus = get_focus_insights()
    decisions = get_decision_insights()
    trends = get_productivity_trends()

    assert tasks["total"] == 0
    assert tasks["completion_rate"] == 0.0
    assert tasks["status_distribution"] == {
        "todo": 0,
        "in_progress": 0,
        "done": 0,
    }

    assert focus["total_sessions"] == 0
    assert focus["total_focus_seconds"] == 0

    assert decisions["total"] == 0
    assert decisions["review_rate"] == 0.0

    assert len(trends) == 7
    assert all(item["tasks_created"] == 0 for item in trends)


def test_task_insights_calculates_completion_and_distributions(insights_db):
    today = date.today().isoformat()

    with get_connection() as connection:
        connection.executemany(
            """
            INSERT INTO tasks (
                title, priority, status, created_at, completed_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                ("Task 1", "high", "done", today, today),
                ("Task 2", "medium", "todo", today, None),
                ("Task 3", "low", "done", today, today),
                ("Task 4", "high", "in_progress", today, None),
            ],
        )

    result = get_task_insights()

    assert result["total"] == 4
    assert result["completed"] == 2
    assert result["completion_rate"] == 50.0
    assert result["status_distribution"] == {
        "todo": 1,
        "in_progress": 1,
        "done": 2,
    }
    assert result["priority_distribution"] == {
        "low": 1,
        "medium": 1,
        "high": 2,
    }


def test_focus_insights_excludes_active_sessions_from_completed_time(
    insights_db,
):
    today = date.today().isoformat()

    with get_connection() as connection:
        connection.executemany(
            """
            INSERT INTO focus_sessions (
                started_at, ended_at, interruption_count, notes
            )
            VALUES (?, ?, ?, '')
            """,
            [
                (
                    f"{today}T10:00:00",
                    f"{today}T10:30:00",
                    2,
                ),
                (
                    f"{today}T11:00:00",
                    None,
                    1,
                ),
            ],
        )

    result = get_focus_insights()

    assert result["total_sessions"] == 2
    assert result["completed_sessions"] == 1
    assert result["active_sessions"] == 1
    assert result["total_focus_seconds"] == 1800
    assert result["average_session_seconds"] == 1800
    assert result["total_interruptions"] == 3
    assert result["average_interruptions"] == 2.0


def test_decision_insights_counts_reviewed_decisions(insights_db):
    with get_connection() as connection:
        connection.executemany(
            """
            INSERT INTO decisions (title, reviewed_at)
            VALUES (?, ?)
            """,
            [
                ("Decision 1", "2026-12-01 10:00:00"),
                ("Decision 2", None),
                ("Decision 3", "2026-12-01 11:00:00"),
            ],
        )

    result = get_decision_insights()

    assert result["total"] == 3
    assert result["reviewed"] == 2
    assert result["pending_review"] == 1
    assert result["review_rate"] == 66.7


def test_productivity_trends_includes_requested_number_of_days(
    insights_db,
):
    trends = get_productivity_trends(days=14)

    assert len(trends) == 14
    assert trends[0]["date"] == (
        date.today() - timedelta(days=13)
    ).isoformat()
    assert trends[-1]["date"] == date.today().isoformat()


@pytest.mark.parametrize("invalid_days", [0, -1, 1.5, True, "7", None])
def test_productivity_trends_rejects_invalid_days(
    insights_db,
    invalid_days,
):
    with pytest.raises(ValueError):
        get_productivity_trends(days=invalid_days)