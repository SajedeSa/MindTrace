
import streamlit as st

from src.services.decision_service import (
    create_decision,
    get_decisions,
    get_decision_by_id,
    update_decision,
    review_decision,
    delete_decision,
)


def render_decision_stats():
    """Display decision statistics."""

    decisions = get_decisions()
    reviewed_count = sum(
        1 for decision in decisions
        if decision["reviewed_at"] is not None
    )
    pending_count = len(decisions) - reviewed_count

    columns = st.columns(3)

    metrics = [
        ("TOTAL DECISIONS", len(decisions)),
        ("REVIEWED", reviewed_count),
        ("PENDING REVIEW", pending_count),
    ]

    for column, (label, value) in zip(columns, metrics):
        with column:
            st.markdown(
                f"""
                <div class="mt-card">
                    <div class="mt-card-label">{label}</div>
                    <div class="mt-card-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_create_decision():
    """Render the new-decision form."""

    st.session_state.setdefault("new_decision_form_version", 0)
    version = st.session_state["new_decision_form_version"]

    with st.expander("Record a new decision", expanded=False):
        with st.form(key=f"create_decision_form_{version}"):
            title = st.text_input(
                "Decision title",
                key=f"decision_title_{version}",
            )

            context = st.text_area(
                "Context",
                help="What situation or problem led to this decision?",
                key=f"decision_context_{version}",
            )

            options = st.text_area(
                "Options considered",
                help="Record the alternatives you considered.",
                key=f"decision_options_{version}",
            )

            chosen_option = st.text_input(
                "Chosen option",
                key=f"decision_chosen_{version}",
            )

            expected_outcome = st.text_area(
                "Expected outcome",
                key=f"decision_expected_{version}",
            )

            submitted = st.form_submit_button(
                "Save decision",
                use_container_width=True,
            )

        if submitted:
            try:
                create_decision(
                    title=title,
                    context=context,
                    options=options,
                    chosen_option=chosen_option,
                    expected_outcome=expected_outcome,
                )
            except ValueError as error:
                st.error(str(error))
            else:
                st.session_state["new_decision_form_version"] += 1
                st.success("Decision recorded successfully.")
                st.rerun()


def render_decision_filters():
    """Render search, review filters, and sorting controls."""

    st.markdown("### Find and filter decisions")

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        search = st.text_input(
            "Search decisions",
            placeholder="Search title, context, options, or outcomes...",
            key="decision_search",
        )

    with col2:
        review_filter = st.selectbox(
            "Review status",
            options=["all", "pending", "reviewed"],
            format_func=lambda value: {
                "all": "All decisions",
                "pending": "Pending review",
                "reviewed": "Reviewed",
            }[value],
            key="decision_review_filter",
        )

    with col3:
        sort_by = st.selectbox(
            "Sort by",
            options=["created_at", "title", "reviewed_at"],
            format_func=lambda value: value.replace("_", " ").title(),
            key="decision_sort",
        )

    descending = st.selectbox(
        "Order",
        options=[True, False],
        format_func=lambda value: (
            "Newest / Z–A" if value else "Oldest / A–Z"
        ),
        key="decision_sort_direction",
    )

    reviewed = {
        "all": None,
        "pending": False,
        "reviewed": True,
    }[review_filter]

    return {
        "search": search,
        "reviewed": reviewed,
        "sort_by": sort_by,
        "descending": descending,
    }


def render_decision_table(decisions):
    """Display decisions in a table."""

    if not decisions:
        st.info("No decisions found.")
        return

    table_data = [
        {
            "ID": decision["id"],
            "Title": decision["title"],
            "Chosen option": decision["chosen_option"] or "—",
            "Review status": (
                "Reviewed"
                if decision["reviewed_at"]
                else "Pending"
            ),
            "Created": decision["created_at"],
            "Reviewed at": decision["reviewed_at"] or "—",
        }
        for decision in decisions
    ]

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
    )


def render_decision_details(decision):
    """Display the selected decision and its management forms."""

    st.divider()
    st.subheader(f"Decision #{decision['id']}")

    st.markdown("**Context**")
    st.write(decision["context"] or "No context recorded.")

    st.markdown("**Options considered**")
    st.write(decision["options"] or "No options recorded.")

    st.markdown("**Chosen option**")
    st.write(decision["chosen_option"] or "Not specified.")

    st.markdown("**Expected outcome**")
    st.write(decision["expected_outcome"] or "Not specified.")

    st.markdown("**Actual outcome**")
    st.write(decision["actual_outcome"] or "Not reviewed yet.")

    st.markdown("**Review notes**")
    st.write(decision["review_notes"] or "No review notes.")

    edit_version = st.session_state.get(
        f"edit_decision_version_{decision['id']}", 0
    )
    review_version = st.session_state.get(
        f"review_decision_version_{decision['id']}", 0
    )

    edit_tab, review_tab, delete_tab = st.tabs(
        ["Edit decision", "Review decision", "Delete decision"]
    )

    with edit_tab:
        with st.form(
            key=f"edit_decision_{decision['id']}_{edit_version}"
        ):
            title = st.text_input(
                "Decision title",
                value=decision["title"],
                key=f"edit_title_{decision['id']}_{edit_version}",
            )

            context = st.text_area(
                "Context",
                value=decision["context"],
                key=f"edit_context_{decision['id']}_{edit_version}",
            )

            options = st.text_area(
                "Options considered",
                value=decision["options"],
                key=f"edit_options_{decision['id']}_{edit_version}",
            )

            chosen_option = st.text_input(
                "Chosen option",
                value=decision["chosen_option"],
                key=f"edit_chosen_{decision['id']}_{edit_version}",
            )

            expected_outcome = st.text_area(
                "Expected outcome",
                value=decision["expected_outcome"],
                key=f"edit_expected_{decision['id']}_{edit_version}",
            )

            update_submitted = st.form_submit_button(
                "Update decision",
                use_container_width=True,
            )

        if update_submitted:
            try:
                updated = update_decision(
                    decision_id=decision["id"],
                    title=title,
                    context=context,
                    options=options,
                    chosen_option=chosen_option,
                    expected_outcome=expected_outcome,
                )
            except ValueError as error:
                st.error(str(error))
            else:
                if updated:
                    st.session_state[
                        f"edit_decision_version_{decision['id']}"
                    ] = edit_version + 1
                    st.success("Decision updated successfully.")
                    st.rerun()
                else:
                    st.error("Decision not found.")

    with review_tab:
        with st.form(
            key=f"review_decision_{decision['id']}_{review_version}"
        ):
            actual_outcome = st.text_area(
                "Actual outcome",
                value=decision["actual_outcome"],
                help="What actually happened after implementing the decision?",
                key=f"actual_outcome_{decision['id']}_{review_version}",
            )

            review_notes = st.text_area(
                "Review notes",
                value=decision["review_notes"],
                help="What did you learn? What would you change next time?",
                key=f"review_notes_{decision['id']}_{review_version}",
            )

            review_submitted = st.form_submit_button(
                "Save review",
                use_container_width=True,
            )

        if review_submitted:
            try:
                reviewed = review_decision(
                    decision_id=decision["id"],
                    actual_outcome=actual_outcome,
                    review_notes=review_notes,
                )
            except ValueError as error:
                st.error(str(error))
            else:
                if reviewed:
                    st.session_state[
                        f"review_decision_version_{decision['id']}"
                    ] = review_version + 1
                    st.success("Decision review saved successfully.")
                    st.rerun()
                else:
                    st.error("Decision not found.")

    with delete_tab:
        st.warning(
            "Deleting a decision permanently removes its record."
        )

        with st.form(key=f"delete_decision_{decision['id']}"):
            confirm_delete = st.checkbox(
                "I confirm that I want to delete this decision.",
                key=f"confirm_delete_decision_{decision['id']}",
            )

            delete_submitted = st.form_submit_button(
                "Delete decision",
                use_container_width=True,
            )

        if delete_submitted:
            if not confirm_delete:
                st.error("Please confirm deletion first.")
            else:
                deleted = delete_decision(decision["id"])

                if deleted:
                    st.success("Decision deleted successfully.")
                    st.rerun()
                else:
                    st.error("Decision not found.")


def render_decision_page():
    """Main Decision Journal page."""

    st.markdown(
        """
        <div class="mt-page-heading"><div><div class="mt-eyebrow">THINK WITH INTENTION</div><h1>Decision journal</h1><p class="mt-subtitle">Capture the reasoning behind your choices, then learn from what follows.</p></div><div class="mt-page-mark">02 <span> / 04</span></div></div>
        """,
        unsafe_allow_html=True,
    )

    render_decision_stats()
    st.write("")

    render_create_decision()

    st.divider()

    filters = render_decision_filters()
    decisions = get_decisions(**filters)

    st.write("")
    st.caption(f"{len(decisions)} decisions displayed")

    render_decision_table(decisions)

    if not decisions:
        return

    decision_map = {
        decision["id"]: decision
        for decision in decisions
    }

    st.markdown("### Manage a decision")

    selected_id = st.selectbox(
        "Select decision",
        options=list(decision_map.keys()),
        format_func=lambda decision_id: (
            f"#{decision_id} · {decision_map[decision_id]['title']}"
        ),
        key="selected_decision_id",
    )

    selected_decision = get_decision_by_id(selected_id)

    if selected_decision is not None:
        render_decision_details(selected_decision)
    else:
        st.warning("The selected decision no longer exists.")
