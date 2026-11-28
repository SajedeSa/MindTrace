import streamlit as st
from src.database import init_db
from src.ui.pages import render_overview, render_placeholder
from src.ui.theme import apply_theme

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
else:
    render_placeholder(page)
