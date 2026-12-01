import pandas as pd
import plotly.express as px
import streamlit as st

from src.services.insights_service import (
    get_task_insights,
    get_focus_insights,
    get_decision_insights,
    get_productivity_trends,
)


def format_duration(total_seconds: int) -> str:
    """Format seconds as hours and minutes."""
    total_seconds = max(0, int(total_seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes = remainder // 60

    if hours:
        return f"{hours}h {minutes}m"

    return f"{minutes}m"


def render_task_analytics(task_data):
    st.subheader("Task Analytics")

    columns = st.columns(3)
    metrics = [
        ("Total tasks", task_data["total"]),
        ("Completed tasks", task_data["completed"]),
        ("Completion rate", f'{task_data["completion_rate"]}%'),
    ]

    for column, (label, value) in zip(columns, metrics):
        column.metric(label, value)

    if task_data["total"] == 0:
        st.info("No task data available yet.")
        return

    left, right = st.columns(2)

    with left:
        status_data = pd.DataFrame(
            [
                {"Status": status.replace("_", " ").title(), "Tasks": count}
                for status, count in task_data[
                    "status_distribution"
                ].items()
            ]
        )

        fig = px.pie(
            status_data,
            names="Status",
            values="Tasks",
            title="Task Status Distribution",
            hole=0.45,
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        priority_data = pd.DataFrame(
            [
                {"Priority": priority.title(), "Tasks": count}
                for priority, count in task_data[
                    "priority_distribution"
                ].items()
            ]
        )

        fig = px.bar(
            priority_data,
            x="Priority",
            y="Tasks",
            title="Task Priority Distribution",
            text="Tasks",
        )
        fig.update_traces(textposition="outside")
        st.plotly_chart(fig, use_container_width=True)


def render_focus_analytics(focus_data):
    st.subheader("Focus Analytics")

    columns = st.columns(3)
    metrics = [
        ("Total sessions", focus_data["total_sessions"]),
        (
            "Completed focus time",
            format_duration(focus_data["total_focus_seconds"]),
        ),
        ("Total interruptions", focus_data["total_interruptions"]),
    ]

    for column, (label, value) in zip(columns, metrics):
        column.metric(label, value)

    columns = st.columns(3)
    secondary_metrics = [
        ("Completed sessions", focus_data["completed_sessions"]),
        ("Active sessions", focus_data["active_sessions"]),
        (
            "Average session duration",
            format_duration(focus_data["average_session_seconds"]),
        ),
    ]

    for column, (label, value) in zip(columns, secondary_metrics):
        column.metric(label, value)

    columns = st.columns(2)
    columns[0].metric(
        "Average interruptions per completed session",
        focus_data["average_interruptions"],
    )
    columns[1].metric(
        "Elapsed time in active sessions",
        format_duration(focus_data["active_elapsed_seconds"]),
    )

    st.caption(
        "Completed focus time excludes active sessions. "
        "Interruption totals include both active and completed sessions."
    )

    if focus_data["total_sessions"] == 0:
        st.info("No focus sessions recorded yet.")


def render_decision_analytics(decision_data):
    st.subheader("Decision Analytics")

    columns = st.columns(4)
    metrics = [
        ("Total decisions", decision_data["total"]),
        ("Reviewed", decision_data["reviewed"]),
        ("Pending review", decision_data["pending_review"]),
        ("Review rate", f'{decision_data["review_rate"]}%'),
    ]

    for column, (label, value) in zip(columns, metrics):
        column.metric(label, value)

    if decision_data["total"] == 0:
        st.info("No decisions recorded yet.")


def render_productivity_trends():
    st.subheader("Productivity Trends")

    selected_days = st.selectbox(
        "Analysis period",
        options=[7, 14, 30],
        format_func=lambda days: f"Last {days} days",
        index=0,
        key="insights_period",
    )

    trends = get_productivity_trends(days=selected_days)
    trends_df = pd.DataFrame(trends)

    has_task_activity = (
        trends_df["tasks_created"].sum() > 0
        or trends_df["tasks_completed"].sum() > 0
    )

    has_focus_activity = trends_df["focus_seconds"].sum() > 0

    has_interruptions = trends_df["interruptions"].sum() > 0

    if not has_task_activity and not has_focus_activity and not has_interruptions:
        st.info(
            "There is not enough activity data for this period yet."
        )
        return

    trends_df["date"] = pd.to_datetime(trends_df["date"])

    if has_task_activity:
        task_chart_data = trends_df[
            ["date", "tasks_created", "tasks_completed"]
        ].melt(
            id_vars="date",
            var_name="Activity",
            value_name="Tasks",
        )

        task_chart_data["Activity"] = task_chart_data[
            "Activity"
        ].map(
            {
                "tasks_created": "Created",
                "tasks_completed": "Completed",
            }
        )

        fig = px.line(
            task_chart_data,
            x="date",
            y="Tasks",
            color="Activity",
            markers=True,
            title="Daily Task Activity",
        )
        fig.update_layout(xaxis_title="Date")
        st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)

    if has_focus_activity:
        focus_data = trends_df[trends_df["focus_seconds"] > 0].copy()
        focus_data["focus_minutes"] = (
            focus_data["focus_seconds"] / 60
        ).round(1)

        fig = px.bar(
            focus_data,
            x="date",
            y="focus_minutes",
            title="Daily Completed Focus Time",
            labels={
                "date": "Date",
                "focus_minutes": "Minutes",
            },
        )
        left.plotly_chart(fig, use_container_width=True)
    else:
        left.info("No completed focus time recorded in this period.")

    if has_interruptions:
        interruption_data = trends_df[
            trends_df["interruptions"] > 0
        ]

        fig = px.bar(
            interruption_data,
            x="date",
            y="interruptions",
            title="Daily Interruptions",
            labels={
                "date": "Date",
                "interruptions": "Count",
            },
        )
        right.plotly_chart(fig, use_container_width=True)
    else:
        right.info("No interruptions recorded in this period.")


def render_insights_page():
    # Keep every analytics chart aligned with the charcoal and soft-purple UI.
    px.defaults.template = "plotly_dark"
    px.defaults.color_discrete_sequence = [
        "#c9afea", "#9b83c5", "#8bd5b5", "#e8c58b"
    ]

    st.markdown(
        """
        <div class="mt-page-heading">
            <div>
                <div class="mt-eyebrow">SEE THE BIGGER PICTURE</div>
                <h1>Insights</h1>
                <p class="mt-subtitle">Turn recorded activity into a clearer picture of your habits and progress.</p>
            </div>
            <div class="mt-page-mark">04 <span> / 04</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    task_data = get_task_insights()
    focus_data = get_focus_insights()
    decision_data = get_decision_insights()

    render_task_analytics(task_data)

    st.divider()

    render_focus_analytics(focus_data)

    st.divider()

    render_decision_analytics(decision_data)

    st.divider()

    render_productivity_trends()

    st.caption(
        "Insights are descriptive summaries of recorded data. "
        "They do not establish causal relationships."
    )