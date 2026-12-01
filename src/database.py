import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "mindtrace.db"

BASE_SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    priority TEXT NOT NULL DEFAULT 'medium'
        CHECK (priority IN ('low', 'medium', 'high')),
    status TEXT NOT NULL DEFAULT 'todo'
        CHECK (status IN ('todo', 'in_progress', 'done')),
    estimated_minutes INTEGER CHECK (
        estimated_minutes IS NULL OR estimated_minutes > 0
    ),
    due_date TEXT,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TEXT
);

CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    context TEXT NOT NULL DEFAULT '',
    options TEXT NOT NULL DEFAULT '',
    chosen_option TEXT NOT NULL DEFAULT '',
    expected_outcome TEXT NOT NULL DEFAULT '',
    actual_outcome TEXT NOT NULL DEFAULT '',
    review_notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    reviewed_at TEXT
);

CREATE TABLE IF NOT EXISTS focus_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER,
    started_at TEXT NOT NULL,
    ended_at TEXT,
    interruption_count INTEGER NOT NULL DEFAULT 0
        CHECK (interruption_count >= 0),
    notes TEXT NOT NULL DEFAULT '',
    FOREIGN KEY (task_id) REFERENCES tasks(id) ON DELETE SET NULL
);
"""

# The partial unique index makes the single-active-session rule a database
# invariant, including when multiple requests attempt to start sessions.
ACTIVE_SESSION_INDEX = """
CREATE UNIQUE INDEX IF NOT EXISTS idx_one_active_focus_session
ON focus_sessions((1))
WHERE ended_at IS NULL;
"""

# Keep the index in SCHEMA so isolated schema tests exercise the real constraint.
SCHEMA = BASE_SCHEMA + "\n" + ACTIVE_SESSION_INDEX


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    """Yield a configured connection and always commit/rollback and close it."""

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db() -> None:
    """Create tables, apply additive migrations, and enforce data invariants."""

    with get_connection() as connection:
        # executescript otherwise commits an open transaction before running.
        # Explicit BEGIN keeps schema creation and migrations atomic together.
        connection.executescript("BEGIN IMMEDIATE;\n" + BASE_SCHEMA)

        task_columns = {
            row["name"] for row in connection.execute("PRAGMA table_info(tasks)")
        }
        if "due_date" not in task_columns:
            connection.execute("ALTER TABLE tasks ADD COLUMN due_date TEXT")

        decision_columns = {
            row["name"] for row in connection.execute("PRAGMA table_info(decisions)")
        }
        if "actual_outcome" not in decision_columns:
            connection.execute(
                """
                ALTER TABLE decisions
                ADD COLUMN actual_outcome TEXT NOT NULL DEFAULT ''
                """
            )

        if "review_notes" not in decision_columns:
            connection.execute(
                """
                ALTER TABLE decisions
                ADD COLUMN review_notes TEXT NOT NULL DEFAULT ''
                """
            )

        # Never silently discard legacy sessions to make the new index fit.
        active_count = connection.execute(
            "SELECT COUNT(*) FROM focus_sessions WHERE ended_at IS NULL"
        ).fetchone()[0]

        if active_count > 1:
            raise RuntimeError(
                "Database migration blocked: multiple active focus sessions "
                "exist. Resolve the duplicate active sessions before restarting MindTrace."
            )

        connection.execute(ACTIVE_SESSION_INDEX)
