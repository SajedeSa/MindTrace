
import pytest

from src.database import init_db
from src.services.task_service import create_task
from src.services.focus_service import (
    start_focus_session,
    get_active_focus_session,
    increment_interruption,
    end_focus_session,
    get_focus_sessions,
)


@pytest.fixture(autouse=True)
def setup_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_focus.db"
    monkeypatch.setattr("src.database.DB_PATH", test_db)
    init_db()
    yield


def test_start_focus_session():
    session_id = start_focus_session()

    session = get_active_focus_session()

    assert session is not None
    assert session["id"] == session_id
    assert session["ended_at"] is None


def test_start_focus_session_with_task():
    task_id = create_task(title="Study machine learning")

    session_id = start_focus_session(task_id=task_id)
    session = get_active_focus_session()

    assert session["id"] == session_id
    assert session["task_id"] == task_id
    assert session["task_title"] == "Study machine learning"


def test_start_session_rejects_nonexistent_task():
    with pytest.raises(ValueError):
        start_focus_session(task_id=999)


def test_only_one_active_session_allowed():
    start_focus_session()

    with pytest.raises(ValueError):
        start_focus_session()


def test_increment_interruption():
    session_id = start_focus_session()

    result = increment_interruption(session_id)
    session = get_active_focus_session()

    assert result is True
    assert session["interruption_count"] == 1


def test_end_focus_session():
    session_id = start_focus_session()

    result = end_focus_session(
        session_id,
        notes="Completed a focused study session.",
    )

    sessions = get_focus_sessions()
    session = sessions[0]

    assert result is True
    assert session["ended_at"] is not None
    assert session["notes"] == "Completed a focused study session."


def test_ended_session_cannot_be_interrupted_or_ended_again():
    session_id = start_focus_session()
    end_focus_session(session_id)

    assert increment_interruption(session_id) is False
    assert end_focus_session(session_id) is False


def test_get_focus_sessions():
    first_id = start_focus_session()
    end_focus_session(first_id)

    second_id = start_focus_session()

    sessions = get_focus_sessions()

    assert len(sessions) == 2
    assert sessions[0]["id"] == second_id
    assert sessions[1]["id"] == first_id
