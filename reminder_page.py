import streamlit as st
from datetime import datetime, date
from database import (
    init_db,
    get_tasks_due_today,
    get_tasks_due_soon,
    get_overdue_tasks,
    get_completed_tasks
)


def days_difference(deadline_str):
    try:
        task_date = datetime.strptime(deadline_str, "%Y-%m-%d").date()
        return (task_date - date.today()).days
    except:
        return None


def get_priority_color(priority):
    if priority == "High":
        return "#ff6b6b"
    elif priority == "Medium":
        return "#facc15"
    return "#4ade80"


def show_task_card(task, card_class, emoji):
    task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task
    priority_color = get_priority_color(priority)

    days_left = days_difference(deadline)

    if days_left is None:
        day_text = "Unknown deadline"
    elif days_left < 0:
        overdue_days = abs(days_left)
        if overdue_days == 1:
            day_text = "Overdue by 1 day"
        else:
            day_text = f"Overdue by {overdue_days} days"
    elif days_left == 0:
        day_text = "Due Today"
    elif days_left == 1:
        day_text = "1 day left"
    else:
        day_text = f"{days_left} days left"

    st.markdown(
        f"""
        <div class="task-card {card_class}">
            <div class="task-title">{emoji} {title}</div>
            <div class="task-meta"><b>Description:</b> {description if description else "No description"}</div>
            <div class="task-meta"><b>Deadline:</b> {deadline} ({day_text})</div>
            <div class="task-meta"><b>Priority:</b> <span style="color:{priority_color}; font-weight:700;">{priority}</span></div>
            <div class="task-meta"><b>Category:</b> {category}</div>
            <div class="task-meta"><b>Status:</b> {status}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_reminders():
    init_db()

    due_today = get_tasks_due_today()
    due_soon = get_tasks_due_soon(3)
    overdue_tasks = get_overdue_tasks()
    completed_tasks = get_completed_tasks()

    total_alerts = len(overdue_tasks) + len(due_today) + len(due_soon)

    st.markdown("<div class='main-title'>⏰ Smart Reminder Center</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sub-title'>Stay ahead of deadlines with smart reminders, due-date alerts, and progress tracking.</div>",
        unsafe_allow_html=True
    )

    # ---------------- SMART SUMMARY BOX ----------------
    st.markdown("<div class='section-heading'>📌 Reminder Summary</div>", unsafe_allow_html=True)

    if total_alerts == 0:
        st.success("Great job! You have no urgent reminders right now 🎉")
    else:
        st.markdown(
            f"""
            <div class='glass-card'>
                <p><b>Overdue:</b> {len(overdue_tasks)}</p>
                <p><b>Due Today:</b> {len(due_today)}</p>
                <p><b>Due Soon:</b> {len(due_soon)}</p>
                <p><b>Completed:</b> {len(completed_tasks)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if len(overdue_tasks) > 0:
            st.warning("⚠ You have overdue tasks. Try clearing the oldest or highest-priority one first.")
        elif len(due_today) > 0:
            st.info("📅 You have tasks due today. Focus on finishing them before starting new work.")
        elif len(due_soon) > 0:
            st.info("⏳ You have tasks due soon. Planning a little now will make the next few days easier.")

    # ---------------- OVERDUE ----------------
    st.markdown("<div class='section-heading'>🚨 Overdue Tasks</div>", unsafe_allow_html=True)

    if overdue_tasks:
        for task in overdue_tasks:
            show_task_card(task, "overdue-card", "❌")
    else:
        st.success("No overdue tasks 🎉")

    # ---------------- DUE TODAY ----------------
    st.markdown("<div class='section-heading'>📅 Due Today</div>", unsafe_allow_html=True)

    if due_today:
        for task in due_today:
            show_task_card(task, "today-card", "⚠️")
    else:
        st.info("No tasks due today.")

    # ---------------- DUE SOON ----------------
    st.markdown("<div class='section-heading'>⏳ Due Soon (Next 3 Days)</div>", unsafe_allow_html=True)

    if due_soon:
        for task in due_soon:
            show_task_card(task, "soon-card", "🕒")
    else:
        st.info("No tasks due in the next 3 days.")

    # ---------------- COMPLETED ----------------
    st.markdown("<div class='section-heading'>✅ Recently Completed Tasks</div>", unsafe_allow_html=True)

    if completed_tasks:
        for task in completed_tasks[:10]:
            show_task_card(task, "completed-card", "✔")
    else:
        st.info("No completed tasks yet.")