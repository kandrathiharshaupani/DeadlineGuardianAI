import streamlit as st


def show_profile():
    st.markdown("<div class='main-title'>👤 My Profile</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='sub-title'>Personalize Deadline Guardian AI for your study style, reminders, and productivity preferences.</div>",
        unsafe_allow_html=True
    )

    # Ensure session profile exists
    if "profile" not in st.session_state:
        st.session_state.profile = {
            "name": "",
            "college": "",
            "branch": "",
            "year": "",
            "goal": "",
            "reminder_style": "Friendly",
            "ai_personality": "Study Buddy",
            "preferred_theme": "Ocean Blue",
            "dashboard_style": "Student Mode"
        }

    profile = st.session_state.profile

    # -------- PROFILE OVERVIEW CARD --------
    st.markdown(
        f"""
        <div class='profile-card'>
            <div class='profile-title'>🎓 {profile.get("name", "") if profile.get("name", "") else "Student Profile"}</div>
            <div class='profile-sub'>
                {profile.get("college", "Add your college")} • {profile.get("branch", "Branch")} • {profile.get("year", "Year")}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # -------- EDIT PROFILE FORM --------
    st.markdown("<div class='section-heading'>✏️ Edit Profile</div>", unsafe_allow_html=True)

    with st.form("profile_form"):
        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name", value=profile.get("name", ""))
            college = st.text_input("College / University", value=profile.get("college", ""))
            branch = st.text_input("Branch / Department", value=profile.get("branch", ""))
            year = st.selectbox(
                "Year of Study",
                ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate", "Other"],
                index=0 if not profile.get("year") else
                ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate", "Other"].index(profile.get("year"))
                if profile.get("year") in ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate", "Other"]
                else 0
            )

        with col2:
            goal = st.text_area(
                "Main Academic / Career Goal",
                value=profile.get("goal", ""),
                placeholder="Example: Crack placements, complete hackathon project, score well in semester exams..."
            )

            reminder_style = st.selectbox(
                "Reminder Style",
                ["Friendly", "Strict", "Motivational", "Minimal"],
                index=["Friendly", "Strict", "Motivational", "Minimal"].index(profile.get("reminder_style", "Friendly"))
                if profile.get("reminder_style", "Friendly") in ["Friendly", "Strict", "Motivational", "Minimal"]
                else 0
            )

            ai_personality = st.selectbox(
                "AI Personality",
                ["Study Buddy", "Strict Mentor", "Calm Coach", "Goal Tracker"],
                index=["Study Buddy", "Strict Mentor", "Calm Coach", "Goal Tracker"].index(profile.get("ai_personality", "Study Buddy"))
                if profile.get("ai_personality", "Study Buddy") in ["Study Buddy", "Strict Mentor", "Calm Coach", "Goal Tracker"]
                else 0
            )

        st.markdown("<div class='section-heading'>🎨 Personalization</div>", unsafe_allow_html=True)

        col3, col4 = st.columns(2)

        with col3:
            preferred_theme = st.selectbox(
                "Preferred Theme",
                ["Ocean Blue", "Purple Night", "Forest Green", "Sunset Orange"],
                index=["Ocean Blue", "Purple Night", "Forest Green", "Sunset Orange"].index(profile.get("preferred_theme", "Ocean Blue"))
                if profile.get("preferred_theme", "Ocean Blue") in ["Ocean Blue", "Purple Night", "Forest Green", "Sunset Orange"]
                else 0
            )

        with col4:
            dashboard_style = st.selectbox(
                "Dashboard Style",
                ["Student Mode", "Minimal Mode", "Focus Mode"],
                index=["Student Mode", "Minimal Mode", "Focus Mode"].index(profile.get("dashboard_style", "Student Mode"))
                if profile.get("dashboard_style", "Student Mode") in ["Student Mode", "Minimal Mode", "Focus Mode"]
                else 0
            )

        save_btn = st.form_submit_button("💾 Save Profile")

        if save_btn:
            st.session_state.profile = {
                "name": name.strip(),
                "college": college.strip(),
                "branch": branch.strip(),
                "year": year,
                "goal": goal.strip(),
                "reminder_style": reminder_style,
                "ai_personality": ai_personality,
                "preferred_theme": preferred_theme,
                "dashboard_style": dashboard_style
            }

            # Apply selected theme to main app
            st.session_state.theme = preferred_theme

            st.success("Profile saved successfully!")
            st.rerun()

    # -------- PROFILE SUMMARY --------
    st.markdown("<div class='section-heading'>📌 Current Profile Summary</div>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class='glass-card'>
            <p><b>Name:</b> {st.session_state.profile.get("name", "Not set")}</p>
            <p><b>College:</b> {st.session_state.profile.get("college", "Not set")}</p>
            <p><b>Branch:</b> {st.session_state.profile.get("branch", "Not set")}</p>
            <p><b>Year:</b> {st.session_state.profile.get("year", "Not set")}</p>
            <p><b>Main Goal:</b> {st.session_state.profile.get("goal", "Not set")}</p>
            <p><b>Reminder Style:</b> {st.session_state.profile.get("reminder_style", "Not set")}</p>
            <p><b>AI Personality:</b> {st.session_state.profile.get("ai_personality", "Not set")}</p>
            <p><b>Preferred Theme:</b> {st.session_state.profile.get("preferred_theme", "Not set")}</p>
            <p><b>Dashboard Style:</b> {st.session_state.profile.get("dashboard_style", "Not set")}</p>
        </div>
        """,
        unsafe_allow_html=True
    )