import streamlit as st

from src.database import get_connection


def render_overview() -> None:
    """Render a concise dashboard using only persisted application data."""

    st.markdown(
        '<div class="mt-eyebrow">PERSONAL INTELLIGENCE LAB</div>',
        unsafe_allow_html=True,
    )
    st.title("Your workspace")
    st.markdown(
        '<p class="mt-subtitle">A grounded view of your tasks, decisions, and focused work.</p>',
        unsafe_allow_html=True,
    )

    # Read the dashboard metrics in one connection to keep the snapshot consistent.
    with get_connection() as connection:
        task_count = connection.execute(
            "SELECT COUNT(*) FROM tasks"
        ).fetchone()[0]
        completed_count = connection.execute(
            "SELECT COUNT(*) FROM tasks WHERE status = 'done'"
        ).fetchone()[0]
        decision_count = connection.execute(
            "SELECT COUNT(*) FROM decisions"
        ).fetchone()[0]
        focus_count = connection.execute(
            "SELECT COUNT(*) FROM focus_sessions"
        ).fetchone()[0]
        active_focus_count = connection.execute(
            "SELECT COUNT(*) FROM focus_sessions WHERE ended_at IS NULL"
        ).fetchone()[0]
        recent_tasks = connection.execute(
            """
            SELECT title, status, priority, created_at
            FROM tasks
            ORDER BY created_at DESC, id DESC
            LIMIT 5
            """
        ).fetchall()

    completion_rate = completed_count / task_count if task_count else 0.0

    columns = st.columns(4)
    metrics = [
        ("TOTAL TASKS", task_count, "Tasks in your workspace"),
        ("COMPLETED", completed_count, f"{completion_rate:.0%} completion rate"),
        ("DECISIONS", decision_count, "Entries in your journal"),
        ("FOCUS SESSIONS", focus_count, f"{active_focus_count} currently active"),
    ]

    for column, (label, value, note) in zip(columns, metrics):
        with column:
            st.markdown(
                f'<div class="mt-card"><div class="mt-card-label">{label}</div>'
                f'<div class="mt-card-value">{value}</div>'
                f'<div class="mt-card-note">{note}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    left, right = st.columns([1.25, 1], gap="large")

    with left:
        st.subheader("Workspace modules")
        module_columns = st.columns(2, gap="medium")
        modules = [
            (
                "Tasks",
                "Plan work, prioritize what matters, and track progress across Kanban and table views.",
            ),
            (
                "Decision Journal",
                "Capture context and options, then revisit decisions against their actual outcomes.",
            ),
            (
                "Focus Sessions",
                "Track focused time, interruptions, and the tasks connected to each session.",
            ),
            (
                "Insights",
                "Explore descriptive trends calculated from the activity you have recorded.",
            ),
        ]

        for index, (title, description) in enumerate(modules):
            with module_columns[index % 2]:
                st.markdown(
                    f'<div class="mt-section-card">'
                    f'<div class="mt-section-card-title">{title}</div>'
                    f'<div class="mt-section-card-copy">{description}</div>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
            if index == 1:
                st.write("")

    with right:
        st.subheader("Task completion")
        st.markdown(
            f'<div class="mt-card"><div class="mt-card-label">COMPLETION RATE</div>'
            f'<div class="mt-card-value">{completion_rate:.0%}</div>'
            f'<div class="mt-card-note">{completed_count} of {task_count} tasks completed</div></div>',
            unsafe_allow_html=True,
        )
        st.progress(completion_rate)
        if active_focus_count:
            st.success(
                f"You have {active_focus_count} active focus session"
                f"{'s' if active_focus_count != 1 else ''}."
            )
        else:
            st.caption("No focus session is currently active.")

    st.write("")
    st.subheader("Recently created tasks")
    if recent_tasks:
        st.dataframe(
            [
                {
                    "Task": row["title"],
                    "Status": row["status"].replace("_", " ").title(),
                    "Priority": row["priority"].title(),
                    "Created": row["created_at"],
                }
                for row in recent_tasks
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No tasks yet. Create your first task in the Tasks workspace.")

    st.caption(
        "MindTrace reports descriptive patterns from your recorded data; "
        "it does not infer causes that the data cannot establish."
    )


def render_placeholder(page_name: str) -> None:
    """Render a consistent placeholder for any future workspace module."""

    st.markdown(
        '<div class="mt-eyebrow">MINDTRACE WORKSPACE</div>',
        unsafe_allow_html=True,
    )
    st.title(page_name)
    st.markdown(
        '<p class="mt-subtitle">This module is planned for a future development phase.</p>',
        unsafe_allow_html=True,
    )
    st.info("This workspace is not implemented yet.")
