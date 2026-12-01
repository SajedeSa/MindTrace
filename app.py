import streamlit as st
from src.database import init_db
from src.ui.pages import render_overview, render_placeholder
from src.ui.theme import apply_theme
from src.ui.task_page import render_task_page
from src.ui.decision_page import render_decision_page
from src.ui.focus_page import render_focus_page
from src.ui.insights_page import render_insights_page

st.set_page_config(
    page_title="MindTrace | Personal Intelligence Lab",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()
apply_theme()

with st.sidebar:
    st.markdown("# ◈ MindTrace")
    st.caption("PERSONAL INTELLIGENCE LAB")
    st.divider()
    page = st.radio(
        "WORKSPACE",
        ["Overview", "Tasks", "Decision Journal", "Focus Sessions", "Insights"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("MVP · v0.1.0")

if page == "Overview":
    render_overview()
elif page == "Tasks":
    render_task_page()
elif page == "Decision Journal":
    render_decision_page()
elif page == "Focus Sessions":
    render_focus_page()
elif page == "Focus Sessions":
    render_focus_page()
elif page == "Insights":
    render_insights_page()
else:
    render_placeholder(page)