
from typing import Optional

from src.database import get_connection


SORT_OPTIONS = {
    "created_at": "created_at",
    "title": "title",
    "reviewed_at": "reviewed_at",
}


def _validate_decision(title: str) -> None:
    """Validate the required decision title."""

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Decision title cannot be empty.")


def create_decision(
    title: str,
    context: str = "",
    options: str = "",
    chosen_option: str = "",
    expected_outcome: str = "",
) -> int:
    """Create a decision and return its database ID."""

    _validate_decision(title)

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO decisions (
                title,
                context,
                options,
                chosen_option,
                expected_outcome
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                title.strip(),
                context.strip(),
                options.strip(),
                chosen_option.strip(),
                expected_outcome.strip(),
            ),
        )

        return cursor.lastrowid


def get_decisions(
    search: Optional[str] = None,
    reviewed: Optional[bool] = None,
    sort_by: str = "created_at",
    descending: bool = True,
):
    """Retrieve decisions with optional search, review filter, and sorting."""

    if reviewed is not None and not isinstance(reviewed, bool):
        raise ValueError("Reviewed filter must be True, False, or None.")

    if sort_by not in SORT_OPTIONS:
        raise ValueError("Invalid sorting field.")

    conditions = []
    parameters = []

    if reviewed is True:
        conditions.append("reviewed_at IS NOT NULL")
    elif reviewed is False:
        conditions.append("reviewed_at IS NULL")

    if search and search.strip():
        keyword = f"%{search.strip()}%"
        conditions.append(
            """
            (
                title LIKE ?
                OR context LIKE ?
                OR options LIKE ?
                OR chosen_option LIKE ?
                OR expected_outcome LIKE ?
                OR actual_outcome LIKE ?
                OR review_notes LIKE ?
            )
            """
        )
        parameters.extend([keyword] * 7)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions
        else ""
    )

    direction = "DESC" if descending else "ASC"
    order_column = SORT_OPTIONS[sort_by]

    query = f"""
        SELECT *
        FROM decisions
        {where_clause}
        ORDER BY {order_column} {direction}, id DESC
    """

    with get_connection() as connection:
        return connection.execute(query, parameters).fetchall()


def get_decision_by_id(decision_id: int):
    """Retrieve one decision by its ID."""

    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM decisions WHERE id = ?",
            (decision_id,),
        ).fetchone()


def update_decision(
    decision_id: int,
    title: str,
    context: str = "",
    options: str = "",
    chosen_option: str = "",
    expected_outcome: str = "",
) -> bool:
    """Update decision details without changing its review record."""

    _validate_decision(title)

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE decisions
            SET
                title = ?,
                context = ?,
                options = ?,
                chosen_option = ?,
                expected_outcome = ?
            WHERE id = ?
            """,
            (
                title.strip(),
                context.strip(),
                options.strip(),
                chosen_option.strip(),
                expected_outcome.strip(),
                decision_id,
            ),
        )

        return cursor.rowcount > 0


def review_decision(
    decision_id: int,
    actual_outcome: str = "",
    review_notes: str = "",
) -> bool:
    """Record the actual outcome and review notes for a decision."""

    if not actual_outcome.strip() and not review_notes.strip():
        raise ValueError(
            "At least an actual outcome or review note is required."
        )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE decisions
            SET
                actual_outcome = ?,
                review_notes = ?,
                reviewed_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (
                actual_outcome.strip(),
                review_notes.strip(),
                decision_id,
            ),
        )

        return cursor.rowcount > 0


def delete_decision(decision_id: int) -> bool:
    """Delete a decision by its ID."""

    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM decisions WHERE id = ?",
            (decision_id,),
        )

        return cursor.rowcount > 0
