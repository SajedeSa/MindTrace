import streamlit as st

from src.services.task_service import (
    get_tasks,
    get_task_by_id,
    get_task_stats,
)

from src.ui.components.task_components import (
    render_task_form,
    render_task_card,
    render_delete_confirmation,
    PRIORITY_LABELS,
    STATUS_LABELS,
)


def render_task_stats():
    """Display task statistics."""

    stats = get_task_stats()

    columns = st.columns(4)

    metrics = [
        ("TOTAL TASKS", stats["total"]),
        ("TO DO", stats["todo"]),
        ("IN PROGRESS", stats["in_progress"]),
        ("COMPLETED", stats["done"]),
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


def render_task_filters():
    """Render task search and filtering controls."""

    st.markdown("### Find and filter tasks")

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        search = st.text_input(
            "Search tasks",
            placeholder="Search by title or description...",
        )

    with col2:
        status = st.selectbox(
            "Status",
            options=["all", *STATUS_LABELS.keys()],
            format_func=lambda value: (
                "All statuses" if value == "all" else STATUS_LABELS[value]
            ),
        )

    with col3:
        priority = st.selectbox(
            "Priority",
            options=["all", *PRIORITY_LABELS.keys()],
            format_func=lambda value: (
                "All priorities" if value == "all" else PRIORITY_LABELS[value]
            ),
        )

    sort_col, direction_col = st.columns([2, 1])

    with sort_col:
        sort_by = st.selectbox(
            "Sort by",
            options=[
                "created_at",
                "title",
                "priority",
                "status",
                "due_date",
                "estimated_minutes",
            ],
            format_func=lambda value: value.replace("_", " ").title(),
        )

    with direction_col:
        descending = st.selectbox(
            "Order",
            options=[True, False],
            format_func=lambda value: ("Descending" if value else "Ascending"),
        )

    return {
        "search": search,
        "status": None if status == "all" else status,
        "priority": None if priority == "all" else priority,
        "sort_by": sort_by,
        "descending": descending,
    }


def render_kanban(tasks):
    """Render tasks grouped by status."""

    columns = st.columns(3)

    statuses = ["todo", "in_progress", "done"]

    for column, status in zip(columns, statuses):
        status_tasks = [task for task in tasks if task["status"] == status]

        with column:
            st.markdown(f"### {STATUS_LABELS[status]}")
            st.caption(f"{len(status_tasks)} tasks")

            if not status_tasks:
                st.caption("No tasks here yet.")

            for task in status_tasks:
                render_task_card(task)


def render_task_table(tasks):
    """Render tasks in a sortable table."""

    if not tasks:
        st.info("No tasks found.")
        return

    table_data = [
        {
            "ID": task["id"],
            "Title": task["title"],
            "Priority": PRIORITY_LABELS[task["priority"]],
            "Status": STATUS_LABELS[task["status"]],
            "Estimated (min)": task["estimated_minutes"],
            "Due date": task["due_date"] or "—",
        }
        for task in tasks
    ]

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("### Manage a task")

    task_options = {f"#{task['id']} · {task['title']}": task["id"] for task in tasks}

    selected_label = st.selectbox(
        "Select task",
        options=list(task_options.keys()),
    )

    selected_id = task_options[selected_label]
    selected_task = get_task_by_id(selected_id)

    if selected_task:
        render_task_card(selected_task)


def render_task_page():
    """Main Task Management page."""

    st.markdown(
        """
        <div class="mt-page-heading"><div><div class="mt-eyebrow">PLAN & EXECUTE</div><h1>Task management</h1><p class="mt-subtitle">Turn priorities into progress. Keep your next action visible.</p></div><div class="mt-page-mark">01 <span> / 04</span></div></div>
        """,
        unsafe_allow_html=True,
    )

    render_task_stats()

    st.write("")

    with st.expander("Create a new task", expanded=False):
        if render_task_form():
            st.rerun()

    st.divider()

    filters = render_task_filters()

    tasks = get_tasks(**filters)

    st.write("")

    view_col, count_col = st.columns([2, 1])

    with view_col:
        view = st.segmented_control(
            "View",
            options=["Kanban", "Table"],
            default="Kanban",
            key="task_view",
        )

    with count_col:
        st.caption(f"{len(tasks)} tasks displayed")

    if view == "Kanban":
        render_kanban(tasks)
    else:
        render_task_table(tasks)

    editing_id = st.session_state.get("editing_task_id")

    if editing_id is not None:
        task = get_task_by_id(editing_id)

        if task:
            st.divider()

            with st.expander("Edit task", expanded=True):
                if render_task_form(task):
                    st.session_state.pop("editing_task_id", None)
                    st.rerun()

        else:
            st.session_state.pop("editing_task_id", None)

    deleting_id = st.session_state.get("deleting_task_id")

    if deleting_id is not None:
        task = get_task_by_id(deleting_id)

        if task:
            st.divider()
            render_delete_confirmation(task)

        else:
            st.session_state.pop("deleting_task_id", None)
