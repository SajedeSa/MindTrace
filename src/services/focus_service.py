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
        # The unique index is the final guard if concurrent requests pass the
        # service-level check before either request inserts its session.
        if "idx_one_active_focus_session" in str(error):
            raise ValueError("A focus session is already active.") from error

        # Preserve unrelated integrity errors, such as a foreign-key failure.
        raise
