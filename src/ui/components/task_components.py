
import streamlit as st
from datetime import date

from src.services.task_service import (
    create_task,
    update_task,
    update_task_status,
    delete_task,
)


PRIORITY_LABELS = {
    "low": "Low",
    "medium": "Medium",
    "high": "High",
}

STATUS_LABELS = {
    "todo": "To Do",
    "in_progress": "In Progress",
    "done": "Done",
}


def render_task_form(task=None):
    """Render a reusable task creation/editing form."""

    is_editing = task is not None

    form_version = st.session_state.get(
        "new_task_form_version", 0
    )

    form_token = (
        f"edit_{task['id']}"
        if is_editing
        else f"new_{form_version}"
    )

    with st.form(key=f"task_form_{form_token}"):

        st.markdown(
            "### Edit task" if is_editing else "### Create new task"
        )

        title = st.text_input(
            "Task title",
            value=task["title"] if is_editing else "",
            placeholder="What needs to be done?",
            key=f"title_{form_token}",
        )

        description = st.text_area(
            "Description",
            value=task["description"] if is_editing else "",
            placeholder="Add more details...",
            key=f"description_{form_token}",
        )

        col1, col2 = st.columns(2)

        with col1:
            priority = st.selectbox(
                "Priority",
                options=["low", "medium", "high"],
                index=(
                    ["low", "medium", "high"].index(task["priority"])
                    if is_editing
                    else 1
                ),
                format_func=lambda value: PRIORITY_LABELS[value],
                key=f"priority_{form_token}",
            )

            status = st.selectbox(
                "Status",
                options=["todo", "in_progress", "done"],
                index=(
                    ["todo", "in_progress", "done"].index(task["status"])
                    if is_editing
                    else 0
                ),
                format_func=lambda value: STATUS_LABELS[value],
                key=f"status_{form_token}",
            )

        with col2:
            estimated_minutes = st.number_input(
                "Estimated minutes",
                min_value=0,
                max_value=100000,
                value=(
                    task["estimated_minutes"] or 0
                    if is_editing
                    else 0
                ),
                step=5,
                key=f"minutes_{form_token}",
            )

            existing_due_date = (
                date.fromisoformat(task["due_date"])
                if is_editing and task["due_date"]
                else None
            )

            due_date = st.date_input(
                "Due date",
                value=existing_due_date,
                key=f"due_date_{form_token}",
            )

        submitted = st.form_submit_button(
            "Save changes" if is_editing else "Create task",
            use_container_width=True,
        )

        if submitted:
            try:
                if not title.strip():
                    st.error("Task title is required.")
                    return False

                due_date_value = (
                    due_date.isoformat()
                    if due_date
                    else None
                )

                estimated_value = (
                    int(estimated_minutes)
                    if estimated_minutes > 0
                    else None
                )

                if is_editing:
                    update_task(
                        task_id=task["id"],
                        title=title,
                        description=description,
                        priority=priority,
                        status=status,
                        estimated_minutes=estimated_value,
                        due_date=due_date_value,
                    )

                    st.success("Task updated successfully.")

                else:
                    create_task(
                        title=title,
                        description=description,
                        priority=priority,
                        status=status,
                        estimated_minutes=estimated_value,
                        due_date=due_date_value,
                    )

                    # Generate a fresh form on the next rerun.
                    st.session_state["new_task_form_version"] = (
                        st.session_state.get(
                            "new_task_form_version", 0
                        ) + 1
                    )

                    st.success("Task created successfully.")

                return True

            except ValueError as error:
                st.error(str(error))

            except Exception as error:
                st.error(
                    f"An unexpected error occurred: {error}"
                )

    return False


def render_task_card(task):
    """Render one task card with status and action controls."""

    priority = task["priority"]
    status = task["status"]

    with st.container(border=True):

        st.markdown(f"**{task['title']}**")

        if task["description"]:
            st.caption(task["description"])

        st.markdown(
            f"Priority: **{PRIORITY_LABELS[priority]}**"
        )

        if task["estimated_minutes"]:
            st.caption(
                f"Estimated time: {task['estimated_minutes']} min"
            )

        if task["due_date"]:
            st.caption(f"Due: {task['due_date']}")

        st.divider()

        new_status = st.selectbox(
            "Status",
            options=["todo", "in_progress", "done"],
            index=["todo", "in_progress", "done"].index(status),
            format_func=lambda value: STATUS_LABELS[value],
            key=f"task_status_{task['id']}",
            label_visibility="collapsed",
        )

        if new_status != status:
            update_task_status(task["id"], new_status)
            st.rerun()

        edit_col, delete_col = st.columns(2)

        with edit_col:
            if st.button(
                "Edit",
                key=f"edit_{task['id']}",
                use_container_width=True,
            ):
                st.session_state["editing_task_id"] = task["id"]
                st.rerun()

        with delete_col:
            if st.button(
                "Delete",
                key=f"delete_{task['id']}",
                use_container_width=True,
            ):
                st.session_state["deleting_task_id"] = task["id"]
                st.rerun()


def render_delete_confirmation(task):
    """Ask for confirmation before deleting a task."""

    st.warning(
        f"Are you sure you want to delete **{task['title']}**?"
    )

    confirm_col, cancel_col = st.columns(2)

    with confirm_col:
        if st.button(
            "Confirm delete",
            key=f"confirm_delete_{task['id']}",
            type="primary",
        ):
            delete_task(task["id"])
            st.session_state.pop("deleting_task_id", None)
            st.success("Task deleted.")
            st.rerun()

    with cancel_col:
        if st.button(
            "Cancel",
            key=f"cancel_delete_{task['id']}",
        ):
            st.session_state.pop("deleting_task_id", None)
            st.rerun()
