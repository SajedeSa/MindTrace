
from datetime import date
from typing import Optional

from src.database import get_connection


PRIORITIES = ("low", "medium", "high")
STATUSES = ("todo", "in_progress", "done")

SORT_OPTIONS = {
    "created_at": "created_at",
    "title": "title",
    "priority": "priority",
    "status": "status",
    "due_date": "due_date",
    "estimated_minutes": "estimated_minutes",
}


def _validate_task(
    title: str,
    priority: str,
    status: str,
    estimated_minutes: Optional[int],
    due_date: Optional[str],
) -> None:
    """Validate task data before database operations."""

    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")

    if priority not in PRIORITIES:
        raise ValueError(f"Priority must be one of {PRIORITIES}.")

    if status not in STATUSES:
        raise ValueError(f"Status must be one of {STATUSES}.")

    if estimated_minutes is not None:
        if (
            isinstance(estimated_minutes, bool)
            or not isinstance(estimated_minutes, int)
            or estimated_minutes <= 0
        ):
            raise ValueError(
            "Estimated minutes must be a positive integer."
            )

    if due_date:
        try:
            date.fromisoformat(due_date)
        except ValueError:
            raise ValueError("Due date must use YYYY-MM-DD format.")


def create_task(
    title: str,
    description: str = "",
    priority: str = "medium",
    status: str = "todo",
    estimated_minutes: Optional[int] = None,
    due_date: Optional[str] = None,
) -> int:
    """Create a task and return its database ID."""

    _validate_task(
        title, priority, status, estimated_minutes, due_date
    )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (
                title,
                description,
                priority,
                status,
                estimated_minutes,
                due_date,
                completed_at
            )
            VALUES (?, ?, ?, ?, ?, ?,
                CASE WHEN ? = 'done'
                THEN CURRENT_TIMESTAMP
                ELSE NULL END)
            """,
            (
                title.strip(),
                description.strip(),
                priority,
                status,
                estimated_minutes,
                due_date,
                status,
            ),
        )

        return cursor.lastrowid

def get_tasks(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    search: Optional[str] = None,
    sort_by: str = "created_at",
    descending: bool = True,
):
    """Retrieve tasks with optional filtering and sorting."""

    if status is not None and status not in STATUSES:
        raise ValueError("Invalid status filter.")

    if priority is not None and priority not in PRIORITIES:
        raise ValueError("Invalid priority filter.")

    if sort_by not in SORT_OPTIONS:
        raise ValueError("Invalid sorting field.")

    conditions = []
    parameters = []

    if status:
        conditions.append("status = ?")
        parameters.append(status)

    if priority:
        conditions.append("priority = ?")
        parameters.append(priority)

    if search and search.strip():
        conditions.append("(title LIKE ? OR description LIKE ?)")
        keyword = f"%{search.strip()}%"
        parameters.extend([keyword, keyword])

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions
        else ""
    )

    direction = "DESC" if descending else "ASC"
    order_column = SORT_OPTIONS[sort_by]

    query = f"""
        SELECT *
        FROM tasks
        {where_clause}
        ORDER BY {order_column} {direction}, id DESC
    """

    with get_connection() as connection:
        return connection.execute(
            query, parameters
        ).fetchall()


def get_task_by_id(task_id: int):
    """Retrieve one task by its ID."""

    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()


def update_task(
    task_id: int,
    title: str,
    description: str = "",
    priority: str = "medium",
    status: str = "todo",
    estimated_minutes: Optional[int] = None,
    due_date: Optional[str] = None,
) -> bool:
    """Update an existing task."""

    _validate_task(
        title, priority, status, estimated_minutes, due_date
    )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET
                title = ?,
                description = ?,
                priority = ?,
                status = ?,
                estimated_minutes = ?,
                due_date = ?,
                completed_at = CASE
                    WHEN ? = 'done'
                    THEN COALESCE(completed_at, CURRENT_TIMESTAMP)
                    ELSE NULL
                END
            WHERE id = ?
            """,
            (
                title.strip(),
                description.strip(),
                priority,
                status,
                estimated_minutes,
                due_date,
                status,
                task_id,
            ),
        )

        return cursor.rowcount > 0


def update_task_status(task_id: int, status: str) -> bool:
    """Change task status and manage completion timestamp."""

    if status not in STATUSES:
        raise ValueError("Invalid task status.")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET
                status = ?,
                completed_at = CASE
                    WHEN ? = 'done'
                    THEN COALESCE(completed_at, CURRENT_TIMESTAMP)
                    ELSE NULL
                END
            WHERE id = ?
            """,
            (status, status, task_id),
        )

        return cursor.rowcount > 0


def get_task_stats() -> dict:
    """Return task counts grouped by status."""

    with get_connection() as connection:
        row = connection.execute(
            """
            SELECT
                COUNT(*) AS total,
                SUM(CASE WHEN status = 'todo' THEN 1 ELSE 0 END)
                    AS todo,
                SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END)
                    AS in_progress,
                SUM(CASE WHEN status = 'done' THEN 1 ELSE 0 END)
                    AS done
            FROM tasks
            """
        ).fetchone()

        return {
            "total": row["total"] or 0,
            "todo": row["todo"] or 0,
            "in_progress": row["in_progress"] or 0,
            "done": row["done"] or 0,
        }

def delete_task(task_id: int) -> bool:
    """Delete a task by its ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,),
        )

        return cursor.rowcount > 0
