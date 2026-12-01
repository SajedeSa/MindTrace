import sqlite3

import pytest

from src.database import SCHEMA


def test_schema_creates_core_tables():
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript(SCHEMA)

        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }

        assert {"tasks", "decisions", "focus_sessions"}.issubset(tables)
    finally:
        connection.close()


def test_task_constraints_reject_invalid_priority():
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript(SCHEMA)

        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                "INSERT INTO tasks (title, priority) VALUES (?, ?)",
                ("Test", "urgent"),
            )
    finally:
        connection.close()


def test_only_one_active_focus_session_is_allowed():
    connection = sqlite3.connect(":memory:")
    try:
        connection.executescript(SCHEMA)

        connection.execute(
            "INSERT INTO focus_sessions (started_at) VALUES (?)",
            ("2026-12-01T10:00:00",),
        )

        # A second unfinished session violates the partial unique index.
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                "INSERT INTO focus_sessions (started_at) VALUES (?)",
                ("2026-12-01T11:00:00",),
            )

        # Ending the first session releases the unique slot for the next one.
        connection.execute(
            "UPDATE focus_sessions SET ended_at = ? WHERE id = 1",
            ("2026-12-01T10:30:00",),
        )
        connection.execute(
            "INSERT INTO focus_sessions (started_at) VALUES (?)",
            ("2026-12-01T11:00:00",),
        )

        active_count = connection.execute(
            "SELECT COUNT(*) FROM focus_sessions WHERE ended_at IS NULL"
        ).fetchone()[0]

        assert active_count == 1
    finally:
        connection.close()
