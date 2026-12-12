import streamlit as st
from database import init_db

# ---------------- DATABASE INIT ----------------
init_db()

# ---------------- PAGE IMPORTS ----------------
from dashboard_page import show_dashboard
from profile_page import show_profile
from planner_page import show_planner
from reminder_page import show_reminders
from timer_page import show_timer
from task_manager_page import show_task_manager

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Deadline Guardian AI",
    page_icon="🚀",
    layout="wide"
)

# ---------------- LOAD EXTERNAL CSS ----------------
def load_css():
    try:
        with open("styles.css", "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass  # app will still work even if  is missing

load_css()

# ---------------- THEME FUNCTION ----------------
def apply_theme(theme_name):
    if theme_name == "Ocean Blue":
        bg = "linear-gradient(135deg, #071739, #0b2d63, #102b4e)"
        sidebar = "linear-gradient(180deg, #08142c, #0d2145)"
        button = "linear-gradient(135deg, #3b82f6, #7c3aed)"
        card_bg = "rgba(59, 130, 246, 0.12)"
        card_border = "rgba(96, 165, 250, 0.25)"
        accent = "#93c5fd"
        subtext = "#d8e4ff"
        ai_border = "rgba(120,180,255,0.45)"

    elif theme_name == "Purple Night":
        bg = "linear-gradient(135deg, #1e103d, #3a1c71, #5b2c83)"
        sidebar = "linear-gradient(180deg, #170c30, #2b1455)"
        button = "linear-gradient(135deg, #8b5cf6, #ec4899)"
        card_bg = "rgba(168, 85, 247, 0.14)"
        card_border = "rgba(216, 180, 254, 0.28)"
        accent = "#e9d5ff"
        subtext = "#f3e8ff"
        ai_border = "rgba(236,72,153,0.45)"

    elif theme_name == "Forest Green":
        bg = "linear-gradient(135deg, #052e1b, #14532d, #166534)"
        sidebar = "linear-gradient(180deg, #041f14, #0f3d25)"
        button = "linear-gradient(135deg, #22c55e, #16a34a)"
        card_bg = "rgba(34, 197, 94, 0.13)"
        card_border = "rgba(134, 239, 172, 0.26)"
        accent = "#bbf7d0"
        subtext = "#dcfce7"
        ai_border = "rgba(34,197,94,0.45)"

    elif theme_name == "Sunset Orange":
        bg = "linear-gradient(135deg, #3b0a00, #7c2d12, #c2410c)"
        sidebar = "linear-gradient(180deg, #2b0800, #5c1f0d)"
        button = "linear-gradient(135deg, #f97316, #ef4444)"
        card_bg = "rgba(249, 115, 22, 0.14)"
        card_border = "rgba(253, 186, 116, 0.28)"
        accent = "#fed7aa"
        subtext = "#ffedd5"
        ai_border = "rgba(251,146,60,0.45)"

    else:
        bg = "linear-gradient(135deg, #071739, #0b2d63, #102b4e)"
        sidebar = "linear-gradient(180deg, #08142c, #0d2145)"
        button = "linear-gradient(135deg, #3b82f6, #7c3aed)"
        card_bg = "rgba(59, 130, 246, 0.12)"
        card_border = "rgba(96, 165, 250, 0.25)"
        accent = "#93c5fd"
        subtext = "#d8e4ff"
        ai_border = "rgba(120,180,255,0.45)"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: {bg};
            color: white;
            font-family: 'Segoe UI', sans-serif;
        }}

        section[data-testid="stSidebar"] {{
            background: {sidebar};
            border-right: 1px solid rgba(255,255,255,0.08);
        }}

        section[data-testid="stSidebar"] * {{
            color: white !important;
        }}

        /* ===== TITLES ===== */
        .main-title {{
            font-size: 42px;
            font-weight: 800;
            color: white;
            margin-bottom: 10px;
        }}

        .sub-title {{
            font-size: 18px;
            color: {subtext};
            margin-bottom: 25px;
        }}

        .section-heading {{
            font-size: 28px;
            font-weight: 800;
            color: white;
            margin-bottom: 12px;
            margin-top: 8px;
        }}

        /* ===== STREAMLIT LABELS ===== */
        .stTextInput label,
        .stTextArea label,
        .stSelectbox label,
        .stNumberInput label,
        .stDateInput label,
        .stMultiSelect label,
        .stRadio label {{
            color: white !important;
            font-weight: 600 !important;
        }}

        /* ===== METRIC CARDS ===== */
        .metric-card {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 18px;
            padding: 20px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
            backdrop-filter: blur(12px);
            text-align: center;
            margin-bottom: 15px;
        }}

        .metric-card h3 {{
            margin: 0;
            font-size: 18px;
            color: {accent};
            font-weight: 600;
        }}

        .metric-card h1 {{
            margin-top: 10px;
            margin-bottom: 0;
            font-size: 32px;
            color: white;
            font-weight: 800;
        }}

        /* ===== GLASS CARD ===== */
        .glass-card {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 18px;
            padding: 18px;
            margin-top: 12px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.25);
            backdrop-filter: blur(12px);
            color: white;
        }}

        /* ===== TASK CARD ===== */
        .task-card {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 14px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.22);
        }}

        .task-title {{
            font-size: 20px;
            font-weight: 700;
            color: white;
            margin-bottom: 8px;
        }}

        .task-meta {{
            font-size: 15px;
            color: {subtext};
            margin-bottom: 5px;
        }}

        /* ===== PROFILE CARD ===== */
        .profile-card {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 20px;
            padding: 24px;
            box-shadow: 0 10px 28px rgba(0,0,0,0.25);
            backdrop-filter: blur(12px);
            margin-bottom: 20px;
        }}

        .profile-title {{
            font-size: 26px;
            font-weight: 800;
            color: white;
            margin-bottom: 8px;
        }}

        .profile-sub {{
            font-size: 16px;
            color: {subtext};
        }}

        /* ===== AI BOX ===== */
        .ai-box {{
            background: {card_bg};
            border: 1px solid {ai_border};
            border-radius: 18px;
            padding: 20px;
            margin-top: 16px;
            box-shadow: 0 10px 24px rgba(0,0,0,0.22);
            color: white;
        }}

        /* ===== REMINDER CARDS ===== */
        .reminder-danger {{
            background: linear-gradient(135deg, rgba(255, 76, 76, 0.20), rgba(255, 0, 76, 0.18));
            border: 1px solid rgba(255, 120, 120, 0.4);
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 12px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.25);
            color: white;
        }}

        .reminder-warning {{
            background: linear-gradient(135deg, rgba(255, 196, 0, 0.18), rgba(255, 145, 0, 0.16));
            border: 1px solid rgba(255, 204, 0, 0.35);
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 12px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.25);
            color: white;
        }}

        .reminder-success {{
            background: linear-gradient(135deg, rgba(0, 200, 83, 0.18), rgba(0, 150, 90, 0.15));
            border: 1px solid rgba(0, 255, 140, 0.28);
            border-radius: 16px;
            padding: 16px;
            margin-bottom: 12px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.25);
            color: white;
        }}

        /* ===== INPUTS ===== */
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div {{
            background-color: #ffffff !important;
            border-radius: 12px !important;
            border: 1px solid {card_border} !important;
            color: #000000 !important;
        }}

        input, textarea {{
            color: #000000 !important;
            background-color: #ffffff !important;
            caret-color: #000000 !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: #999999 !important;
            opacity: 1 !important;
        }}

        /* ===== SELECTBOX FIX ===== */
        div[data-baseweb="select"] > div {{
            background-color: #ffffff !important;
            border-radius: 12px !important;
            border: 1px solid {card_border} !important;
            min-height: 44px !important;
            color: #000000 !important;
        }}

        div[data-baseweb="select"] span,
        div[data-baseweb="select"] input,
        div[data-baseweb="select"] svg,
        div[data-baseweb="select"] div {{
            color: #000000 !important;
            fill: #000000 !important;
        }}

        div[role="listbox"] {{
            background-color: #ffffff !important;
            border: 1px solid #d1d5db !important;
            border-radius: 12px !important;
            z-index: 99999 !important;
        }}

        div[role="option"] {{
            background-color: #ffffff !important;
            color: #000000 !important;
        }}

        div[role="option"] * {{
            color: #000000 !important;
            fill: #000000 !important;
        }}

        div[role="option"]:hover {{
            background-color: #f3f4f6 !important;
            color: #000000 !important;
        }}

        div[aria-selected="true"] {{
            background-color: #e5e7eb !important;
            color: #000000 !important;
        }}

        /* ===== DATE PICKER ===== */
        .stDateInput input {{
            color: #000000 !important;
            background-color: #ffffff !important;
            caret-color: #000000 !important;
        }}

        div[data-baseweb="calendar"] {{
            z-index: 9999 !important;
            background-color: #ffffff !important;
        }}

        div[data-baseweb="calendar"] * {{
            color: #000000 !important;
        }}

        div[data-baseweb="calendar"] button {{
            background-color: #f0f0f0 !important;
            color: #000000 !important;
        }}

        div[data-baseweb="calendar"] button:hover {{
            background-color: #e0e0e0 !important;
        }}

        /* ===== BUTTONS ===== */
        .stButton > button {{
            width: 100%;
            border-radius: 14px;
            border: none;
            padding: 12px 18px;
            font-weight: 700;
            font-size: 16px;
            color: white;
            background: {button};
            box-shadow: 0 8px 18px rgba(0,0,0,0.25);
            transition: 0.3s ease;
        }}

        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 12px 24px rgba(0,0,0,0.35);
        }}

        /* ===== PROGRESS BAR ===== */
        .stProgress > div > div > div > div {{
            background: {button};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# ---------------- SESSION STATE DEFAULTS ----------------
if "theme" not in st.session_state:
    st.session_state.theme = "Ocean Blue"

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

# Apply selected theme
apply_theme(st.session_state.theme)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚀 Deadline Guardian AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "My Profile",
        "Task Manager",
        "AI Planner",
        "Reminders",
        "Study Timer"
    ]
)

# ---------------- PAGE ROUTING ----------------
if page == "Dashboard":
    show_dashboard()

elif page == "My Profile":
    show_profile()

elif page == "Task Manager":
    show_task_manager()

elif page == "AI Planner":
    show_planner()

elif page == "Reminders":
    show_reminders()

elif page == "Study Timer":
    show_timer()