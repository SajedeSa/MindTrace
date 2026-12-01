
import pytest

from src.database import init_db
from src.services.task_service import (
    create_task,
    get_tasks,
    get_task_by_id,
    update_task,
    update_task_status,
    delete_task,
    get_task_stats,
)


@pytest.fixture(autouse=True)
def setup_database(tmp_path, monkeypatch):
    """Use a separate temporary database for every test."""

    test_db = tmp_path / "test_mindtrace.db"

    monkeypatch.setattr(
        "src.database.DB_PATH",
        test_db,
    )

    init_db()

    yield


def test_create_task():
    task_id = create_task(
        title="Study Python",
        description="Review advanced concepts",
        priority="high",
        estimated_minutes=60,
        due_date="2026-12-10",
    )

    task = get_task_by_id(task_id)

    assert task is not None
    assert task["title"] == "Study Python"
    assert task["priority"] == "high"
    assert task["status"] == "todo"
    assert task["estimated_minutes"] == 60
    assert task["due_date"] == "2026-12-10"


def test_create_task_rejects_empty_title():
    with pytest.raises(ValueError):
        create_task(title="   ")


def test_create_task_rejects_invalid_priority():
    with pytest.raises(ValueError):
        create_task(
            title="Invalid task",
            priority="urgent",
        )


def test_create_task_rejects_invalid_due_date():
    with pytest.raises(ValueError):
        create_task(
            title="Invalid date",
            due_date="2026-15-40",
        )


def test_get_tasks_filters_by_status():
    create_task("Task 1")
    task_id = create_task("Task 2")

    update_task_status(task_id, "done")

    tasks = get_tasks(status="done")

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Task 2"


def test_update_task():
    task_id = create_task("Old title")

    result = update_task(
        task_id=task_id,
        title="New title",
        description="Updated description",
        priority="high",
        status="in_progress",
        estimated_minutes=45,
        due_date="2026-12-15",
    )

    task = get_task_by_id(task_id)

    assert result is True
    assert task["title"] == "New title"
    assert task["priority"] == "high"
    assert task["status"] == "in_progress"


def test_update_task_status_sets_completed_at():
    task_id = create_task("Complete this task")

    result = update_task_status(task_id, "done")
    task = get_task_by_id(task_id)

    assert result is True
    assert task["completed_at"] is not None


def test_update_task_status_clears_completed_at():
    task_id = create_task("Reopen task")

    update_task_status(task_id, "done")
    update_task_status(task_id, "todo")

    task = get_task_by_id(task_id)

    assert task["completed_at"] is None


def test_delete_task():
    task_id = create_task("Delete me")

    result = delete_task(task_id)

    assert result is True
    assert get_task_by_id(task_id) is None


def test_task_statistics():
    create_task("Task 1")
    task_2 = create_task("Task 2")
    task_3 = create_task("Task 3")

    update_task_status(task_2, "in_progress")
    update_task_status(task_3, "done")

    stats = get_task_stats()

    assert stats == {
        "total": 3,
        "todo": 1,
        "in_progress": 1,
        "done": 1,
    }
