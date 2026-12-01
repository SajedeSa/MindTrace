from datetime import datetime
from html import escape

import streamlit as st

from src.database import get_connection


def render_overview() -> None:
    """Render the main dashboard with a more editorial, action-oriented layout."""

    now = datetime.now()
    hour = now.hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
    date_label = now.strftime("%A, %B %d")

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
        open_tasks = connection.execute(
            """
            SELECT title, status, priority, due_date
            FROM tasks
            WHERE status != 'done'
            ORDER BY
                CASE priority WHEN 'high' THEN 0 WHEN 'medium' THEN 1 ELSE 2 END,
                CASE WHEN due_date IS NULL THEN 1 ELSE 0 END,
                due_date ASC,
                created_at DESC
            LIMIT 4
            """
        ).fetchall()

    completion_rate = completed_count / task_count if task_count else 0.0
    remaining_tasks = task_count - completed_count

    st.markdown(
        f"""
        <section class="mt-hero">
            <div class="mt-hero-content">
                <div class="mt-eyebrow">YOUR PERSONAL INTELLIGENCE SPACE</div>
                <div class="mt-hero-title">{greeting},<br><span>make today count.</span></div>
                <p class="mt-hero-copy">
                    A clearer view of what matters, what is moving, and where
                    your attention is going.
                </p>
                <div class="mt-hero-meta">
                    <span class="mt-live-dot"></span>
                    YOUR WORKSPACE IS READY
                    <span class="mt-hero-date">{date_label}</span>
                </div>
            </div>
            <div class="mt-hero-orbit" aria-hidden="true">
                <div class="mt-orbit-ring mt-orbit-ring-one"></div>
                <div class="mt-orbit-ring mt-orbit-ring-two"></div>
                <div class="mt-orbit-core">M</div>
                <span class="mt-orbit-node mt-node-one"></span>
                <span class="mt-orbit-node mt-node-two"></span>
                <span class="mt-orbit-node mt-node-three"></span>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="mt-section-heading"><div><span class="mt-eyebrow">AT A GLANCE</span><h2>Your progress</h2></div><span class="mt-section-note">A snapshot of your activity</span></div>', unsafe_allow_html=True)

    metrics = [
        ("01", "ALL TASKS", task_count, "Everything on your plate", "mt-metric-lilac"),
        ("02", "COMPLETED", completed_count, f"{completion_rate:.0%} of all tasks", "mt-metric-green"),
        ("03", "TO FOCUS ON", remaining_tasks, "Tasks still in progress", "mt-metric-peach"),
        ("04", "DECISIONS", decision_count, "Choices captured", "mt-metric-blue"),
    ]
    columns = st.columns(4, gap="medium")
    for column, (number, label, value, note, accent_class) in zip(columns, metrics):
        with column:
            st.markdown(
                f'<div class="mt-stat-card {accent_class}">'
                f'<div class="mt-stat-top"><span>{number}</span><span class="mt-stat-indicator"></span></div>'
                f'<div class="mt-stat-label">{label}</div>'
                f'<div class="mt-stat-value">{value}</div>'
                f'<div class="mt-stat-note">{note}</div></div>',
                unsafe_allow_html=True,
            )

    st.write("")
    left, right = st.columns([1.35, 1], gap="large")

    with left:
        st.markdown(
            '<div class="mt-section-heading mt-heading-compact"><div><span class="mt-eyebrow">YOUR TOOLKIT</span><h2>Workspaces</h2></div></div>',
            unsafe_allow_html=True,
        )
        modules = [
            ("01", "Tasks", "Turn priorities into progress.", "PLAN · ORGANIZE · COMPLETE", "mt-module-purple", "Tasks"),
            ("02", "Decision journal", "Make choices visible. Learn from outcomes.", "CAPTURE · REFLECT · LEARN", "mt-module-blue", "Decision Journal"),
            ("03", "Focus sessions", "Protect your attention and track deep work.", "FOCUS · MEASURE · IMPROVE", "mt-module-green", "Focus Sessions"),
            ("04", "Insights", "Find patterns in the work you record.", "OBSERVE · UNDERSTAND · ADJUST", "mt-module-peach", "Insights"),
        ]
        module_columns = st.columns(2, gap="medium")
        for index, (number, title, copy, tags, module_class, target_page) in enumerate(modules):
            with module_columns[index % 2]:
                # The full card is a normal link, so it remains keyboard-accessible
                # and works without custom JavaScript or a third-party component.
                st.markdown(
                    f'<a class="mt-module-link" href="?page={target_page}" '
                    f'aria-label="Open {target_page} workspace">'
                    f'<div class="mt-module-card {module_class}">'
                    f'<div class="mt-module-number">{number}</div>'
                    f'<div class="mt-module-title">{title}</div>'
                    f'<div class="mt-module-copy">{copy}</div>'
                    f'<div class="mt-module-tags">{tags}</div>'
                    f'<div class="mt-module-open">OPEN WORKSPACE <span aria-hidden="true">↗</span></div>'
                    f'</div></a>',
                    unsafe_allow_html=True,
                )

    with right:
        st.markdown(
            '<div class="mt-section-heading mt-heading-compact"><div><span class="mt-eyebrow">MOMENTUM</span><h2>Task completion</h2></div></div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="mt-progress-panel">'
            f'<div class="mt-progress-top"><span>Overall completion</span><strong>{completion_rate:.0%}</strong></div>'
            f'<div class="mt-progress-track"><span style="width:{completion_rate * 100:.1f}%"></span></div>'
            f'<div class="mt-progress-bottom"><span>{completed_count} completed</span><span>{remaining_tasks} remaining</span></div>'
            f'<div class="mt-progress-divider"></div>'
            f'<div class="mt-focus-status"><span class="mt-status-pulse"></span>'
            f'<div><strong>{active_focus_count} active focus sessions</strong>'
            f'<small>{"Your focus timer is running." if active_focus_count else "No active session right now."}</small></div></div>'
            f'<div class="mt-focus-total"><span>Sessions recorded</span><strong>{focus_count}</strong></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown(
        '<div class="mt-section-heading"><div><span class="mt-eyebrow">NEXT UP</span><h2>Tasks that need attention</h2></div></div>',
        unsafe_allow_html=True,
    )

    if open_tasks:
        for task in open_tasks:
            title = escape(str(task["title"]))
            status = escape(str(task["status"]).replace("_", " ").title())
            priority = escape(str(task["priority"]).title())
            due_date = escape(str(task["due_date"])) if task["due_date"] else "No due date"
            priority_class = f'mt-priority-{task["priority"]}'
            st.markdown(
                f'<div class="mt-task-row">'
                f'<div class="mt-task-priority {priority_class}"></div>'
                f'<div class="mt-task-row-main"><strong>{title}</strong>'
                f'<span>{status} <i>·</i> {due_date}</span></div>'
                f'<span class="mt-task-chip">{priority}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
    else:
        st.markdown(
            '<div class="mt-empty-state"><div class="mt-empty-mark">✦</div>'
            '<strong>You are all caught up.</strong>'
            '<span>There are no open tasks in your workspace.</span></div>',
            unsafe_allow_html=True,
        )

    st.caption(
        "MindTrace presents descriptive patterns from your recorded activity; "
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
