
from datetime import datetime

import streamlit as st

from src.services.focus_service import (
    start_focus_session,
    get_active_focus_session,
    increment_interruption,
    end_focus_session,
    get_focus_sessions,
)
from src.services.task_service import get_tasks


def format_duration(total_seconds: int) -> str:
    """Format seconds as HH:MM:SS."""

    total_seconds = max(0, int(total_seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def calculate_duration(started_at: str, ended_at: str = None) -> int:
    """Calculate session duration in seconds."""

    start = datetime.fromisoformat(started_at)
    end = (
        datetime.fromisoformat(ended_at)
        if ended_at
        else datetime.now()
    )

    return max(0, int((end - start).total_seconds()))


def render_focus_stats(sessions):
    """Display focus session statistics."""

    total_seconds = sum(
        calculate_duration(
            session["started_at"],
            session["ended_at"],
        )
        for session in sessions
    )

    total_interruptions = sum(
        session["interruption_count"]
        for session in sessions
    )

    columns = st.columns(3)

    metrics = [
        ("TOTAL SESSIONS", len(sessions)),
        ("TOTAL FOCUS TIME", format_duration(total_seconds)),
        ("INTERRUPTIONS", total_interruptions),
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


@st.fragment(run_every="1s")
def render_live_timer():
    """Refresh the active session timer every second."""

    session = get_active_focus_session()

    if session is None:
        st.info("There is no active focus session.")
        return

    elapsed = calculate_duration(session["started_at"])

    st.markdown("### Active focus session")

    st.markdown(
        f"""
        <div class="mt-card">
            <div class="mt-card-label">ELAPSED TIME</div>
            <div style="
                font-size: 2.8rem;
                font-weight: 700;
                font-variant-numeric: tabular-nums;
                padding: 0.5rem 0;
            ">
                {format_duration(elapsed)}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        f"Started: {session['started_at']}"
    )

    st.caption(
        f"Task: {session['task_title'] or 'Independent session'}"
    )

    st.caption(
        f"Interruptions: {session['interruption_count']}"
    )


def render_start_session(tasks):
    """Render the session start form."""

    st.markdown("### Start a focus session")

    task_map = {
        task["id"]: task["title"]
        for task in tasks
    }

    task_options = [None, *task_map.keys()]

    with st.form("start_focus_session_form"):
        selected_task_id = st.selectbox(
            "Related task",
            options=task_options,
            format_func=lambda task_id: (
                "Independent session"
                if task_id is None
                else f"#{task_id} · {task_map[task_id]}"
            ),
        )

        submitted = st.form_submit_button(
            "Start session",
            use_container_width=True,
        )

    if submitted:
        try:
            start_focus_session(task_id=selected_task_id)
        except ValueError as error:
            st.error(str(error))
        else:
            st.success("Focus session started.")
            st.rerun()


def render_active_session_controls(session):
    """Render interruption and session-ending controls."""

    st.markdown("### Session controls")

    if st.button(
        "Record an interruption",
        use_container_width=True,
        key=f"interrupt_session_{session['id']}",
    ):
        updated = increment_interruption(session["id"])

        if updated:
            st.rerun()
        else:
            st.error("The active session could not be updated.")

    with st.form(key=f"end_session_form_{session['id']}"):
        notes = st.text_area(
            "Session notes",
            placeholder="What did you work on? How did the session go?",
        )

        submitted = st.form_submit_button(
            "End focus session",
            use_container_width=True,
        )

    if submitted:
        ended = end_focus_session(
            session_id=session["id"],
            notes=notes,
        )

        if ended:
            st.success("Focus session completed.")
            st.rerun()
        else:
            st.error("The session is no longer active.")


def render_focus_history(sessions):
    """Display the focus session history."""

    st.markdown("### Session history")

    if not sessions:
        st.info("No focus sessions recorded yet.")
        return

    history_data = []

    for session in sessions:
        duration = calculate_duration(
            session["started_at"],
            session["ended_at"],
        )

        history_data.append(
            {
                "ID": session["id"],
                "Task": session["task_title"] or "Independent",
                "Started": session["started_at"],
                "Ended": session["ended_at"] or "Active",
                "Duration": format_duration(duration),
                "Interruptions": session["interruption_count"],
                "Notes": session["notes"],
            }
        )

    st.dataframe(
        history_data,
        use_container_width=True,
        hide_index=True,
    )


def render_focus_page():
    """Main Focus Sessions page."""

    st.markdown(
        """
        <div class="mt-page-heading"><div><div class="mt-eyebrow">PROTECT YOUR ATTENTION</div><h1>Focus sessions</h1><p class="mt-subtitle">Make space for deep work. Track your time, interruptions, and momentum.</p></div><div class="mt-page-mark">03 <span> / 04</span></div></div>
        """,
        unsafe_allow_html=True,
    )

    active_session = get_active_focus_session()

    if active_session is None:
        tasks = get_tasks(sort_by="created_at", descending=True)
        render_start_session(tasks)
    else:
        render_live_timer()
        render_active_session_controls(active_session)

    st.divider()

    sessions = get_focus_sessions()

    render_focus_stats(sessions)

    st.write("")

    render_focus_history(sessions)
