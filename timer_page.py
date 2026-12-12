import streamlit as st
import time


def show_timer():
    # ---------- SESSION STATE ----------
    if "timer_running" not in st.session_state:
        st.session_state.timer_running = False

    if "timer_mode" not in st.session_state:
        st.session_state.timer_mode = "Focus"

    if "timer_seconds" not in st.session_state:
        st.session_state.timer_seconds = 25 * 60

    if "completed_sessions" not in st.session_state:
        st.session_state.completed_sessions = 0

    if "current_task_name" not in st.session_state:
        st.session_state.current_task_name = ""

    # ---------- PAGE HEADER ----------
    st.markdown(
        """
        <div class='main-title'>⏰ Study Timer</div>
        <div class='sub-title'>
            Stay focused with Pomodoro sessions, track your study progress, and finish work without distractions.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- SESSION SETTINGS ----------
    st.markdown("<div class='section-heading'>🎯 Start a Focus Session</div>", unsafe_allow_html=True)

    task_name = st.text_input(
        "What are you working on right now?",
        value=st.session_state.current_task_name,
        placeholder="Example: Finish DSA assignment / Learn Python / Revise exam notes"
    )

    mode = st.selectbox(
        "Choose Session Type",
        ["Focus", "Short Break", "Long Break"],
        index=["Focus", "Short Break", "Long Break"].index(st.session_state.timer_mode)
    )

    # default minutes based on mode
    if mode == "Focus":
        default_minutes = 25
    elif mode == "Short Break":
        default_minutes = 5
    else:
        default_minutes = 15

    minutes = st.number_input(
        "Enter time in minutes",
        min_value=1,
        max_value=180,
        value=default_minutes,
        step=1
    )

    # ---------- BUTTONS ----------
    col1, col2, col3 = st.columns(3)

    with col1:
        start_clicked = st.button("🚀 Start Session")

    with col2:
        stop_clicked = st.button("⏹ Stop Session")

    with col3:
        reset_clicked = st.button("🔄 Reset Timer")

    # ---------- HANDLE BUTTON ACTIONS ----------
    if start_clicked:
        st.session_state.timer_running = True
        st.session_state.timer_mode = mode
        st.session_state.timer_seconds = int(minutes * 60)
        st.session_state.current_task_name = task_name.strip()

    if stop_clicked:
        st.session_state.timer_running = False
        st.warning("Session stopped.")

    if reset_clicked:
        st.session_state.timer_running = False
        if st.session_state.timer_mode == "Focus":
            st.session_state.timer_seconds = 25 * 60
        elif st.session_state.timer_mode == "Short Break":
            st.session_state.timer_seconds = 5 * 60
        else:
            st.session_state.timer_seconds = 15 * 60
        st.info("Timer reset successfully.")

    # ---------- TIMER DISPLAY ----------
    st.markdown("<div class='section-heading'>🕒 Live Timer</div>", unsafe_allow_html=True)

    timer_placeholder = st.empty()
    progress_placeholder = st.empty()
    status_placeholder = st.empty()

    total_seconds = max(st.session_state.timer_seconds, 1)

    # Show task card
    current_task = st.session_state.current_task_name if st.session_state.current_task_name else "No task selected"
    st.markdown(
        f"""
        <div class='glass-card'>
            <h3>📚 Current Session</h3>
            <p><b>Mode:</b> {st.session_state.timer_mode}</p>
            <p><b>Task:</b> {current_task}</p>
            <p><b>Completed Focus Sessions:</b> {st.session_state.completed_sessions}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- RUN TIMER ----------
    if st.session_state.timer_running:
        start_total = st.session_state.timer_seconds

        while st.session_state.timer_running and st.session_state.timer_seconds >= 0:
            mins = st.session_state.timer_seconds // 60
            secs = st.session_state.timer_seconds % 60

            timer_placeholder.markdown(
                f"""
                <div class='metric-card' style='text-align:center;'>
                    <h3>{st.session_state.timer_mode} Timer</h3>
                    <h1 style='font-size:48px;'>{mins:02d}:{secs:02d}</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

            completed = start_total - st.session_state.timer_seconds
            progress_value = completed / start_total if start_total > 0 else 0
            progress_placeholder.progress(min(progress_value, 1.0))

            if st.session_state.timer_mode == "Focus":
                status_placeholder.info("📵 Focus only on your current task. Avoid phone and notifications.")
            elif st.session_state.timer_mode == "Short Break":
                status_placeholder.info("☕ Take a short break. Stretch and drink water.")
            else:
                status_placeholder.info("🌿 Long break time. Relax your mind before the next session.")

            if st.session_state.timer_seconds == 0:
                st.session_state.timer_running = False

                if st.session_state.timer_mode == "Focus":
                    st.session_state.completed_sessions += 1
                    st.success("🎉 Focus session completed successfully!")
                elif st.session_state.timer_mode == "Short Break":
                    st.success("✅ Short break completed. Ready to study again!")
                else:
                    st.success("🌟 Long break completed. Start your next deep work session!")

                break

            time.sleep(1)
            st.session_state.timer_seconds -= 1
            st.rerun()

    else:
        mins = st.session_state.timer_seconds // 60
        secs = st.session_state.timer_seconds % 60

        timer_placeholder.markdown(
            f"""
            <div class='metric-card' style='text-align:center;'>
                <h3>{st.session_state.timer_mode} Timer</h3>
                <h1 style='font-size:48px;'>{mins:02d}:{secs:02d}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

        progress_placeholder.progress(0)

    # ---------- STUDY TIPS ----------
    st.markdown("<div class='section-heading'>💡 Focus Tips</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class='glass-card'>
            <ul>
                <li>Choose one clear task before starting the timer.</li>
                <li>Keep your phone away during focus sessions.</li>
                <li>Use 25 min focus + 5 min break for Pomodoro study.</li>
                <li>After 4 focus sessions, take a 15 min long break.</li>
                <li>Write down distracting thoughts and continue studying.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- SESSION SUMMARY ----------
    st.markdown("<div class='section-heading'>📊 Session Summary</div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class='glass-card'>
            <p><b>Current Mode:</b> {st.session_state.timer_mode}</p>
            <p><b>Current Task:</b> {current_task}</p>
            <p><b>Completed Focus Sessions:</b> {st.session_state.completed_sessions}</p>
            <p><b>Next Suggestion:</b> {'Take a break' if st.session_state.completed_sessions and st.session_state.completed_sessions % 4 == 0 else 'Start another focus session'}</p>
        </div>
        """,
        unsafe_allow_html=True
    )