import sqlite3
from src.database import SCHEMA

def test_schema_creates_core_tables():
    connection = sqlite3.connect(":memory:")
    connection.executescript(SCHEMA)

    tables = {
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
    }

    assert {"tasks", "decisions", "focus_sessions"}.issubset(tables)

def test_task_constraints_reject_invalid_priority():
    connection = sqlite3.connect(":memory:")
    connection.executescript(SCHEMA)

    try:
        connection.execute("INSERT INTO tasks (title, priority) VALUES (?, ?)", ("Test", "urgent"))
        assert False, "Invalid priority should have been rejected"
    except sqlite3.IntegrityError:
        pass
