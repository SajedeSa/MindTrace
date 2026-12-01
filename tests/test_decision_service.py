
import pytest

from src.database import init_db
from src.services.decision_service import (
    create_decision,
    get_decisions,
    get_decision_by_id,
    update_decision,
    review_decision,
    delete_decision,
)


@pytest.fixture(autouse=True)
def setup_database(tmp_path, monkeypatch):
    test_db = tmp_path / "test_decisions.db"
    monkeypatch.setattr("src.database.DB_PATH", test_db)
    init_db()
    yield


def test_create_decision():
    decision_id = create_decision(
        title="Choose a research topic",
        context="MSc thesis planning",
        options="Option A\nOption B",
        chosen_option="Option A",
        expected_outcome="Find an accessible research direction",
    )

    decision = get_decision_by_id(decision_id)

    assert decision is not None
    assert decision["title"] == "Choose a research topic"
    assert decision["chosen_option"] == "Option A"
    assert decision["reviewed_at"] is None


def test_create_decision_rejects_empty_title():
    with pytest.raises(ValueError):
        create_decision(title="   ")


def test_get_decisions_search():
    create_decision(title="Research topic selection")
    create_decision(title="Daily study schedule")

    results = get_decisions(search="Research")

    assert len(results) == 1
    assert results[0]["title"] == "Research topic selection"


def test_get_decisions_review_filter():
    first_id = create_decision(title="Decision one")
    create_decision(title="Decision two")

    review_decision(
        first_id,
        actual_outcome="The result was successful.",
    )

    reviewed = get_decisions(reviewed=True)
    pending = get_decisions(reviewed=False)

    assert len(reviewed) == 1
    assert reviewed[0]["id"] == first_id
    assert len(pending) == 1
    assert pending[0]["title"] == "Decision two"


def test_update_decision():
    decision_id = create_decision(title="Original title")

    result = update_decision(
        decision_id,
        title="Updated title",
        context="Updated context",
    )

    decision = get_decision_by_id(decision_id)

    assert result is True
    assert decision["title"] == "Updated title"
    assert decision["context"] == "Updated context"


def test_review_decision():
    decision_id = create_decision(title="Test decision")

    result = review_decision(
        decision_id,
        actual_outcome="Expected result achieved.",
        review_notes="The initial assumptions were accurate.",
    )

    decision = get_decision_by_id(decision_id)

    assert result is True
    assert decision["actual_outcome"] == "Expected result achieved."
    assert decision["review_notes"] == (
        "The initial assumptions were accurate."
    )
    assert decision["reviewed_at"] is not None


def test_review_decision_rejects_empty_review():
    decision_id = create_decision(title="Test decision")

    with pytest.raises(ValueError):
        review_decision(decision_id)


def test_delete_decision():
    decision_id = create_decision(title="Decision to delete")

    result = delete_decision(decision_id)

    assert result is True
    assert get_decision_by_id(decision_id) is None
