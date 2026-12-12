import streamlit as st
from gemini_agent import generate_study_plan


def show_planner():
    st.markdown(
        """
        <div class='main-title'>🤖 AI Planner</div>
        <div class='sub-title'>
            Build a smart execution plan for exams, hackathons, assignments, projects, and important goals.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- INTRO CARD ----------
    st.markdown(
        """
        <div class='glass-card'>
            <h3>✨ What this AI Planner does</h3>
            <p>
            Enter your goal, available study/work hours, deadline, and priority.
            Deadline Guardian AI will create a structured execution plan with action steps,
            day-wise breakdown, risk alerts, reminders, and productivity guidance.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------- INPUT SECTION ----------
    st.markdown("<div class='section-heading'>📝 Plan Your Goal</div>", unsafe_allow_html=True)

    goal = st.text_area(
        "Task / Goal",
        height=150,
        placeholder="Example: Complete hackathon project before 29th June, prepare final PPT, improve UI, finish deployment, and submit all required links."
    )

    col1, col2 = st.columns(2)

    with col1:
        available_hours = st.number_input(
            "Available Hours Per Day",
            min_value=1,
            max_value=24,
            value=3
        )

    with col2:
        priority = st.selectbox(
            "Priority Level",
            ["High", "Medium", "Low"]
        )

    deadline = st.text_input(
        "Deadline",
        placeholder="Example: 29 June 2026, 2 PM / Tomorrow evening / Sunday night"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🚀 Generate Smart AI Plan"):
        if not goal.strip():
            st.warning("Please enter your task or goal first.")
            return

        with st.spinner("Deadline Guardian AI is building your execution plan..."):
            plan = generate_study_plan(
                user_goal=goal,
                available_hours=available_hours,
                deadline=deadline,
                priority=priority
            )

        st.markdown("<div class='section-heading'>📌 Your AI Productivity Plan</div>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class='ai-box'>
                <pre style="white-space: pre-wrap; font-family: inherit; color: white; font-size: 15px;">{plan}</pre>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ---------- EXAMPLE SECTION ----------
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<div class='section-heading'>💡 Example Goal Ideas</div>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(
            """
            <div class='task-card'>
                <div class='task-title'>🎯 Hackathon Example</div>
                <div class='task-meta'>
                Complete Deadline Guardian AI before 29 June, improve dashboard UI,
                finish task manager, reminders, profile page, AI planner, deployment,
                GitHub cleanup, and Google Doc submission.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_b:
        st.markdown(
            """
            <div class='task-card'>
                <div class='task-title'>📚 Exam Example</div>
                <div class='task-meta'>
                Prepare for ServiceNow CSA exam in 7 days, revise important modules,
                practice MCQs, make short notes, and schedule revision time daily.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )