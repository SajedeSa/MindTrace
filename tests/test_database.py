import sqlite3

import pytest

from src.database import BASE_SCHEMA, SCHEMA, init_db, get_connection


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


def test_init_db_rejects_legacy_duplicate_active_sessions(tmp_path, monkeypatch):
    test_db = tmp_path / "legacy_mindtrace.db"
    monkeypatch.setattr("src.database.DB_PATH", test_db)

    # Build a legacy database without the new active-session index.
    connection = sqlite3.connect(test_db)
    connection.executescript(BASE_SCHEMA)
    connection.executemany(
        "INSERT INTO focus_sessions (started_at) VALUES (?)",
        [
            ("2026-12-01T10:00:00",),
            ("2026-12-01T11:00:00",),
        ],
    )
    connection.commit()
    connection.close()

    with pytest.raises(RuntimeError, match="multiple active focus sessions"):
        init_db()


def test_deleting_task_preserves_focus_session_and_clears_task_link(
    tmp_path, monkeypatch
):
    test_db = tmp_path / "foreign_keys.db"
    monkeypatch.setattr("src.database.DB_PATH", test_db)
    init_db()

    with get_connection() as connection:
        task_id = connection.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            ("Linked task",),
        ).lastrowid
        session_id = connection.execute(
            """
            INSERT INTO focus_sessions (task_id, started_at)
            VALUES (?, ?)
            """,
            (task_id, "2026-12-01T10:00:00"),
        ).lastrowid

    with get_connection() as connection:
        connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    with get_connection() as connection:
        session = connection.execute(
            "SELECT id, task_id FROM focus_sessions WHERE id = ?",
            (session_id,),
        ).fetchone()

    assert session["id"] == session_id
    assert session["task_id"] is None
