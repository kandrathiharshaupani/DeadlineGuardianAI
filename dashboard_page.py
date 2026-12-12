import streamlit as st
from datetime import datetime, date
from database import init_db, get_all_tasks


def get_days_left(deadline_str):
    try:
        deadline_date = datetime.strptime(str(deadline_str), "%Y-%m-%d").date()
        return (deadline_date - date.today()).days
    except:
        return None


def show_dashboard():
    init_db()
    tasks = get_all_tasks()

    # ---------------- BASIC COUNTS ----------------
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task[7] == "Completed")
    pending_tasks = sum(1 for task in tasks if task[7] == "Pending")
    in_progress_tasks = sum(1 for task in tasks if task[7] == "In Progress")

    overdue_count = 0
    due_today_count = 0
    due_soon_count = 0
    urgent_tasks = []

    for task in tasks:
        task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task
        days_left = get_days_left(deadline)

        if status != "Completed" and days_left is not None:
            if days_left < 0:
                overdue_count += 1
            elif days_left == 0:
                due_today_count += 1
            elif 0 < days_left <= 3:
                due_soon_count += 1

            if priority == "High" or (days_left is not None and days_left <= 2):
                urgent_tasks.append(task)

    completion_percent = 0
    if total_tasks > 0:
        completion_percent = int((completed_tasks / total_tasks) * 100)

    # ---------------- PROFILE DATA ----------------
    profile = st.session_state.get("profile", {})
    user_name = profile.get("name", "").strip()
    main_goal = profile.get("goal", "").strip()
    reminder_style = profile.get("reminder_style", "Friendly")
    ai_personality = profile.get("ai_personality", "Study Buddy")

    # ---------------- PAGE HEADER ----------------
    greeting_name = user_name if user_name else "Student"

    st.markdown(
        f"""
        <div class='main-title'>📊 Dashboard</div>
        <div class='sub-title'>
            Welcome back, <b>{greeting_name}</b> 👋<br>
            Track your productivity, deadlines, and progress from one place.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- TOP METRIC CARDS ----------------
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Total Tasks</h3>
                <h1>{total_tasks}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Completed</h3>
                <h1>{completed_tasks}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Pending</h3>
                <h1>{pending_tasks}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>In Progress</h3>
                <h1>{in_progress_tasks}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------- SECOND ROW METRICS ----------------
    col5, col6, col7, col8 = st.columns(4)

    with col5:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Overdue</h3>
                <h1>{overdue_count}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col6:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Due Today</h3>
                <h1>{due_today_count}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col7:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Due Soon</h3>
                <h1>{due_soon_count}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col8:
        st.markdown(
            f"""
            <div class="metric-card">
                <h3>Completion</h3>
                <h1>{completion_percent}%</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------- PROGRESS OVERVIEW ----------------
    st.markdown("<div class='section-heading'>📈 Progress Overview</div>", unsafe_allow_html=True)

    if total_tasks > 0:
        st.progress(completion_percent / 100)
        st.markdown(
            f"""
            <div class='glass-card'>
                <p><b>{completed_tasks}/{total_tasks}</b> tasks completed</p>
                <p><b>Completion Rate:</b> {completion_percent}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.info("No tasks yet. Add tasks in Task Manager to start tracking your work.")

    # ---------------- STUDENT PROFILE SUMMARY ----------------
    st.markdown("<div class='section-heading'>👤 Student Profile Summary</div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class='glass-card'>
            <p><b>Name:</b> {profile.get("name", "-") if profile.get("name", "") else "-"}</p>
            <p><b>College:</b> {profile.get("college", "-") if profile.get("college", "") else "-"}</p>
            <p><b>Branch:</b> {profile.get("branch", "-") if profile.get("branch", "") else "-"}</p>
            <p><b>Year:</b> {profile.get("year", "-") if profile.get("year", "") else "-"}</p>
            <p><b>Main Goal:</b> {main_goal if main_goal else "-"}</p>
            <p><b>Reminder Style:</b> {reminder_style}</p>
            <p><b>AI Personality:</b> {ai_personality}</p>
            <p><b>Preferred Theme:</b> {profile.get("preferred_theme", "Ocean Blue")}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- URGENT TASKS ----------------
    st.markdown("<div class='section-heading'>🚨 Urgent Tasks</div>", unsafe_allow_html=True)

    if urgent_tasks:
        shown = 0
        for task in urgent_tasks:
            if shown >= 5:
                break

            task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task
            days_left = get_days_left(deadline)

            if priority == "High":
                priority_color = "#ff6b6b"
            elif priority == "Medium":
                priority_color = "#facc15"
            else:
                priority_color = "#4ade80"

            if days_left is None:
                deadline_text = "Unknown deadline"
            elif days_left < 0:
                deadline_text = f"Overdue by {abs(days_left)} day(s)"
            elif days_left == 0:
                deadline_text = "Due Today"
            elif days_left == 1:
                deadline_text = "1 day left"
            else:
                deadline_text = f"{days_left} days left"

            st.markdown(
                f"""
                <div class="task-card overdue-card">
                    <div class="task-title">⚠ {title}</div>
                    <div class="task-meta"><b>Deadline:</b> {deadline} ({deadline_text})</div>
                    <div class="task-meta"><b>Priority:</b> <span style="color:{priority_color}; font-weight:700;">{priority}</span></div>
                    <div class="task-meta"><b>Category:</b> {category}</div>
                    <div class="task-meta"><b>Status:</b> {status}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            shown += 1
    else:
        st.success("No urgent tasks right now 🎉")

    # ---------------- RECENT TASKS ----------------
    st.markdown("<div class='section-heading'>🕒 Recent Tasks</div>", unsafe_allow_html=True)

    if not tasks:
        st.info("No tasks available.")
        return

    for task in tasks[:5]:
        task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task

        if priority == "High":
            priority_color = "#ff6b6b"
        elif priority == "Medium":
            priority_color = "#facc15"
        else:
            priority_color = "#4ade80"

        days_left = get_days_left(deadline)
        if days_left is None:
            deadline_text = "Unknown deadline"
        elif days_left < 0:
            deadline_text = f"Overdue by {abs(days_left)} day(s)"
        elif days_left == 0:
            deadline_text = "Due Today"
        elif days_left == 1:
            deadline_text = "1 day left"
        else:
            deadline_text = f"{days_left} days left"

        st.markdown(
            f"""
            <div class="task-card">
                <div class="task-title">{title}</div>
                <div class="task-meta"><b>Description:</b> {description if description else "No description"}</div>
                <div class="task-meta"><b>Deadline:</b> {deadline} ({deadline_text})</div>
                <div class="task-meta"><b>Priority:</b> <span style="color:{priority_color}; font-weight:700;">{priority}</span></div>
                <div class="task-meta"><b>Category:</b> {category}</div>
                <div class="task-meta"><b>Status:</b> {status}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------------- SMART PRODUCTIVITY MESSAGE ----------------
    st.markdown("<div class='section-heading'>💡 Smart Productivity Insight</div>", unsafe_allow_html=True)

    if total_tasks == 0:
        message = "Start by adding your first task in Task Manager. Once tasks are added, your dashboard will show deadlines, progress, and reminders."
    elif overdue_count > 0:
        message = "You have overdue tasks. Clear the oldest or highest-priority task first to reduce stress quickly."
    elif due_today_count > 0:
        message = "You have tasks due today. Focus on finishing them before starting new tasks."
    elif due_soon_count > 0:
        message = "A few tasks are due soon. Planning the next 2–3 days now will make your week easier."
    elif completion_percent >= 80:
        message = "Excellent progress! You're staying on top of your tasks really well."
    elif completion_percent >= 50:
        message = "Good progress so far. Keep going and try to finish a few pending tasks today."
    else:
        message = "You still have several pending tasks. Try picking one small task and finishing it first to build momentum."

    st.markdown(
        f"""
        <div class='glass-card'>
            <p>{message}</p>
        </div>
        """,
        unsafe_allow_html=True
    )