import streamlit as st
from datetime import date
from database import (
    init_db,
    add_task,
    get_all_tasks,
    update_task_status,
    delete_task,
    update_task
)


def show_task_manager():
    init_db()

    st.markdown("<div class='main-title'>📝 Task Manager</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sub-title'>Add, edit, filter, track, and manage your deadlines in one place.</div>",
        unsafe_allow_html=True
    )

    # ---------------- SESSION STATE ----------------
    if "editing_task_id" not in st.session_state:
        st.session_state.editing_task_id = None

    # ---------------- ADD TASK FORM ----------------
    st.markdown("<div class='section-heading'>➕ Add New Task</div>", unsafe_allow_html=True)

    with st.form("task_form", clear_on_submit=True):
        title = st.text_input("Task Title")
        description = st.text_area("Task Description")
        deadline = st.date_input("Deadline", min_value=date.today())
        priority = st.selectbox("Priority", ["High", "Medium", "Low"])
        category = st.selectbox(
            "Category",
            ["Hackathon", "Exam", "Assignment", "Project", "Personal", "Other"]
        )
        estimated_hours = st.number_input(
            "Estimated Hours Needed",
            min_value=0.5,
            max_value=100.0,
            value=1.0,
            step=0.5
        )
        status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])

        submitted = st.form_submit_button("Save Task")

        if submitted:
            if not title.strip():
                st.error("Please enter a task title.")
            else:
                add_task(
                    title=title.strip(),
                    description=description.strip(),
                    deadline=str(deadline),
                    priority=priority,
                    category=category,
                    estimated_hours=estimated_hours,
                    status=status
                )
                st.success("Task added successfully!")
                st.rerun()

    # ---------------- LOAD TASKS ----------------
    tasks = get_all_tasks()

    # ---------------- TASK SUMMARY ----------------
    st.markdown("<div class='section-heading'>📊 Task Summary</div>", unsafe_allow_html=True)

    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task[7] == "Completed")
    pending_tasks = sum(1 for task in tasks if task[7] == "Pending")
    progress_tasks = sum(1 for task in tasks if task[7] == "In Progress")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total", total_tasks)
    col2.metric("Completed", completed_tasks)
    col3.metric("Pending", pending_tasks)
    col4.metric("In Progress", progress_tasks)

    # ---------------- SEARCH + FILTER ----------------
    st.markdown("<div class='section-heading'>🔍 Search & Filter Tasks</div>", unsafe_allow_html=True)

    colf1, colf2, colf3 = st.columns(3)

    with colf1:
        search_query = st.text_input("Search by task title")

    with colf2:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Pending", "In Progress", "Completed"]
        )

    with colf3:
        priority_filter = st.selectbox(
            "Filter by Priority",
            ["All", "High", "Medium", "Low"]
        )

    # ---------------- APPLY FILTERS ----------------
    filtered_tasks = []

    for task in tasks:
        task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task

        if search_query and search_query.lower() not in title.lower():
            continue

        if status_filter != "All" and status != status_filter:
            continue

        if priority_filter != "All" and priority != priority_filter:
            continue

        filtered_tasks.append(task)

    # ---------------- SHOW TASKS ----------------
    st.markdown("<div class='section-heading'>📋 All Tasks</div>", unsafe_allow_html=True)

    if not filtered_tasks:
        st.info("No tasks match your filters.")
        return

    for task in filtered_tasks:
        task_id, title, description, deadline, priority, category, estimated_hours, status, created_at = task

        # Priority color
        if priority == "High":
            priority_color = "#ff6b6b"
        elif priority == "Medium":
            priority_color = "#facc15"
        else:
            priority_color = "#4ade80"

        # Status badge color
        if status == "Completed":
            status_color = "#22c55e"
        elif status == "In Progress":
            status_color = "#3b82f6"
        else:
            status_color = "#f59e0b"

        # ---------------- TASK CARD ----------------
        st.markdown(
            f"""
            <div class="task-card">
                <div class="task-title">{title}</div>
                <div class="task-meta"><b>Description:</b> {description if description else "No description"}</div>
                <div class="task-meta"><b>Deadline:</b> {deadline}</div>
                <div class="task-meta"><b>Priority:</b> <span style="color:{priority_color}; font-weight:700;">{priority}</span></div>
                <div class="task-meta"><b>Category:</b> {category}</div>
                <div class="task-meta"><b>Estimated Hours:</b> {estimated_hours}</div>
                <div class="task-meta"><b>Status:</b> <span style="color:{status_color}; font-weight:700;">{status}</span></div>
                <div class="task-meta"><b>Created At:</b> {created_at}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------- ACTION BUTTONS ----------------
        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            if st.button(f"🎉 Completed #{task_id}", key=f"complete_{task_id}"):
                update_task_status(task_id, "Completed")
                st.success(f"Task '{title}' marked as Completed.")
                st.rerun()

        with col2:
            if st.button(f"⏳ In Progress #{task_id}", key=f"progress_{task_id}"):
                update_task_status(task_id, "In Progress")
                st.success(f"Task '{title}' marked as In Progress.")
                st.rerun()

        with col3:
            if st.button(f"🔄 Pending #{task_id}", key=f"pending_{task_id}"):
                update_task_status(task_id, "Pending")
                st.success(f"Task '{title}' marked as Pending.")
                st.rerun()

        with col4:
            if st.button(f"✏ Edit #{task_id}", key=f"edit_{task_id}"):
                st.session_state.editing_task_id = task_id
                st.rerun()

        with col5:
            if st.button(f"🗑 Delete #{task_id}", key=f"delete_{task_id}"):
                delete_task(task_id)
                st.warning(f"Task '{title}' deleted.")
                if st.session_state.editing_task_id == task_id:
                    st.session_state.editing_task_id = None
                st.rerun()

        # ---------------- EDIT FORM ----------------
        if st.session_state.editing_task_id == task_id:
            st.markdown("<div class='section-heading'>✏ Edit Task</div>", unsafe_allow_html=True)

            try:
                year, month, day = map(int, str(deadline).split("-"))
                deadline_date = date(year, month, day)
            except:
                deadline_date = date.today()

            with st.form(f"edit_form_{task_id}"):
                new_title = st.text_input("Edit Task Title", value=title)
                new_description = st.text_area("Edit Description", value=description if description else "")
                new_deadline = st.date_input("Edit Deadline", value=deadline_date, min_value=date.today())

                priority_options = ["High", "Medium", "Low"]
                priority_index = priority_options.index(priority) if priority in priority_options else 0
                new_priority = st.selectbox("Edit Priority", priority_options, index=priority_index)

                category_options = ["Hackathon", "Exam", "Assignment", "Project", "Personal", "Other"]
                category_index = category_options.index(category) if category in category_options else 0
                new_category = st.selectbox("Edit Category", category_options, index=category_index)

                new_estimated_hours = st.number_input(
                    "Edit Estimated Hours",
                    min_value=0.5,
                    max_value=100.0,
                    value=float(estimated_hours),
                    step=0.5
                )

                status_options = ["Pending", "In Progress", "Completed"]
                status_index = status_options.index(status) if status in status_options else 0
                new_status = st.selectbox("Edit Status", status_options, index=status_index)

                col_save, col_cancel = st.columns(2)

                with col_save:
                    save_edit = st.form_submit_button("💾 Save Changes")

                with col_cancel:
                    cancel_edit = st.form_submit_button("❌ Cancel")

                if save_edit:
                    if not new_title.strip():
                        st.error("Task title cannot be empty.")
                    else:
                        update_task(
                            task_id=task_id,
                            title=new_title.strip(),
                            description=new_description.strip(),
                            deadline=str(new_deadline),
                            priority=new_priority,
                            category=new_category,
                            estimated_hours=new_estimated_hours,
                            status=new_status
                        )
                        st.session_state.editing_task_id = None
                        st.success(f"Task '{new_title}' updated successfully!")
                        st.rerun()

                if cancel_edit:
                    st.session_state.editing_task_id = None
                    st.rerun()

        st.markdown("---")