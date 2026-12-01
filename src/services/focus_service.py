import sqlite3
from datetime import datetime
from typing import Optional

from src.database import get_connection


def _current_timestamp() -> str:
    """Return the current local timestamp in ISO format."""

    return datetime.now().isoformat(timespec="seconds")


def start_focus_session(task_id: Optional[int] = None) -> int:
    """Start a focus session and return its database ID."""

    if task_id is not None:
        if (
            isinstance(task_id, bool)
            or not isinstance(task_id, int)
            or task_id <= 0
        ):
            raise ValueError("Task ID must be a positive integer.")

    try:
        with get_connection() as connection:
            if task_id is not None:
                task = connection.execute(
                    "SELECT id FROM tasks WHERE id = ?",
                    (task_id,),
                ).fetchone()

                if task is None:
                    raise ValueError("The selected task does not exist.")

            active_session = connection.execute(
                """
                SELECT id
                FROM focus_sessions
                WHERE ended_at IS NULL
                LIMIT 1
                """
            ).fetchone()

            if active_session is not None:
                raise ValueError("A focus session is already active.")

            cursor = connection.execute(
                """
                INSERT INTO focus_sessions (task_id, started_at)
                VALUES (?, ?)
                """,
                (task_id, _current_timestamp()),
            )

            return cursor.lastrowid

    except sqlite3.IntegrityError as error:
        # The database index closes the race where two callers both pass the
        # service-level check before either one inserts an active session.
        if "idx_one_active_focus_session" in str(error):
            raise ValueError("A focus session is already active.") from error

        # Do not disguise unrelated integrity errors (for example, FK errors).
        raise


def get_active_focus_session():
    """Retrieve the currently active focus session, if one exists."""

    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                focus_sessions.*,
                tasks.title AS task_title
            FROM focus_sessions
            LEFT JOIN tasks ON tasks.id = focus_sessions.task_id
            WHERE focus_sessions.ended_at IS NULL
            ORDER BY focus_sessions.id DESC
            LIMIT 1
            """
        ).fetchone()


def increment_interruption(session_id: int) -> bool:
    """Increase the interruption count of an active session."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE focus_sessions
            SET interruption_count = interruption_count + 1
            WHERE id = ? AND ended_at IS NULL
            """,
            (session_id,),
        )

        return cursor.rowcount > 0


def end_focus_session(
    session_id: int,
    notes: str = "",
) -> bool:
    """End an active focus session and save its notes."""

    if not isinstance(notes, str):
        raise ValueError("Session notes must be text.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE focus_sessions
            SET
                ended_at = ?,
                notes = ?
            WHERE id = ? AND ended_at IS NULL
            """,
            (
                _current_timestamp(),
                notes.strip(),
                session_id,
            ),
        )

        return cursor.rowcount > 0


def get_focus_sessions():
    """Retrieve all focus sessions with their related task titles."""

    with get_connection() as connection:
        return connection.execute(
            """
            SELECT
                focus_sessions.*,
                tasks.title AS task_title
            FROM focus_sessions
            LEFT JOIN tasks ON tasks.id = focus_sessions.task_id
            ORDER BY focus_sessions.started_at DESC, focus_sessions.id DESC
            """
        ).fetchall()
