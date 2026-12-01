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

PAGES = [
    "Overview",
    "Tasks",
    "Decision Journal",
    "Focus Sessions",
    "Insights",
]

# A dashboard card can request a workspace through the URL. Transfer that
# request to the sidebar radio before the widget is created, then clean the URL.
requested_page = st.query_params.get("page")
if requested_page in PAGES:
    st.session_state["workspace_navigation"] = requested_page
    del st.query_params["page"]

with st.sidebar:
    # A compact brand block keeps navigation visually distinct from page content.
    st.markdown(
        """
        <div class="mt-brand">
            <div class="mt-brand-mark">◈</div>
            <div>
                <div class="mt-brand-name">MindTrace</div>
                <div class="mt-brand-caption">PERSONAL INTELLIGENCE LAB</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()

    page = st.radio(
        "WORKSPACE",
        PAGES,
        label_visibility="collapsed",
        key="workspace_navigation",
    )

    st.divider()
    st.caption("LOCAL WORKSPACE")
    st.caption("Version 0.1.0 · Your data stays on this device")

if page == "Overview":
    render_overview()
elif page == "Tasks":
    render_task_page()
elif page == "Decision Journal":
    render_decision_page()
elif page == "Focus Sessions":
    render_focus_page()
elif page == "Insights":
    render_insights_page()
else:
    render_placeholder(page)
