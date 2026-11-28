import streamlit as st
from src.database import get_connection

def render_overview() -> None:
    st.markdown(
        '<div class="mt-eyebrow">PERSONAL INTELLIGENCE LAB</div>',
        unsafe_allow_html=True,
    )
    st.title("Your overview")
    st.markdown(
        '<p class="mt-subtitle">A clearer view of your work, decisions, and attention.</p>',
        unsafe_allow_html=True,
    )

    with get_connection() as connection:
        task_count = connection.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        completed_count = connection.execute(
            "SELECT COUNT(*) FROM tasks WHERE status = 'done'"
        ).fetchone()[0]
        decision_count = connection.execute("SELECT COUNT(*) FROM decisions").fetchone()[0]
        focus_count = connection.execute("SELECT COUNT(*) FROM focus_sessions").fetchone()[0]

    columns = st.columns(4)
    metrics = [
        ("TOTAL TASKS", task_count, "Tasks recorded"),
        ("COMPLETED", completed_count, "Tasks marked done"),
        ("DECISIONS", decision_count, "Journal entries"),
        ("FOCUS SESSIONS", focus_count, "Sessions recorded"),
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
    left, right = st.columns([1.35, 1])
    with left:
        st.subheader("Workspace")
        st.markdown(
            "- **Tasks:** capture work and track completion.\n"
            "- **Decision Journal:** record choices and review outcomes.\n"
            "- **Focus Sessions:** measure focused work and interruptions.\n"
            "- **Insights:** discover patterns once enough data exists."
        )
    with right:
        st.subheader("Project status")
        st.info("Foundation is ready. Data-entry workflows and analytics come next.")
        st.caption(
            "MindTrace will only report patterns supported by the data you record."
        )

def render_placeholder(page_name: str) -> None:
    st.markdown(
        '<div class="mt-eyebrow">MINDTRACE WORKSPACE</div>',
        unsafe_allow_html=True,
    )
    st.title(page_name)
    st.markdown(
        '<p class="mt-subtitle">This module is planned for the next development phase.</p>',
        unsafe_allow_html=True,
    )
    st.info("The application shell is working. This module will be implemented next.")
