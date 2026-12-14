import streamlit as st
import pandas as pd

from database import get_assessment_history

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MediPredict Dashboard",
    page_icon="🏥",
    layout="wide"
)

# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login to access your dashboard.")
    st.stop()

user_id = st.session_state.user_id
username = st.session_state.username

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #092F30;
    color: #E8F0EC;
}

header {
    visibility: hidden;
}

.block-container {
    padding-top: 2rem;
}

.dashboard-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 750;
}

.dashboard-subtitle {
    color: #A8C4BC;
    font-size: 15px;
}

.metric-card {
    background: #153F3D;
    border: 1px solid #315B54;
    border-radius: 13px;
    padding: 23px;
    min-height: 130px;
}

.metric-label {
    color: #A8C4BC;
    font-size: 14px;
}

.metric-value {
    color: #70D4BA;
    font-size: 30px;
    font-weight: 750;
    margin-top: 10px;
}

.section-title {
    color: #FFFFFF;
    font-size: 22px;
    font-weight: 650;
    margin-top: 30px;
    margin-bottom: 15px;
}

.assessment-card {
    background: #153F3D;
    border: 1px solid #315B54;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 12px;
    min-height: 155px;
}

.assessment-name {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 600;
}

.assessment-description {
    color: #A8C4BC;
    font-size: 14px;
}

.assessment-highlight {
    color: #70D4BA;
    font-weight: 600;
}

div.stButton > button {
    background: #54BDA9;
    color: #073A35;
    border: none;
    border-radius: 8px;
    font-weight: 650;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("MediPredict+")

st.sidebar.write(f"Welcome, {username}")

st.sidebar.markdown("---")

st.sidebar.caption("HEALTHCARE NAVIGATION")

st.sidebar.info("You are viewing your Dashboard.")

# ---------------- HEADER ----------------

st.markdown(
    f'<div class="dashboard-title">Welcome back, {username}!</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Monitor your health assessments and personal health insights.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------- FETCH HISTORY ----------------

try:
    history = get_assessment_history(user_id)
except Exception as e:
    st.error(f"Unable to load assessment history: {e}")
    st.stop()

history = history or []

# ---------------- CALCULATE STATISTICS ----------------

total_assessments = len(history)

diabetes_count = sum(
    1 for item in history
    if str(item[0]).lower() == "diabetes"
)

heart_count = sum(
    1 for item in history
    if "heart" in str(item[0]).lower()
)

# ---------------- METRIC CARDS ----------------

st.markdown(
    '<div class="section-title">Your Health Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Assessments</div>
        <div class="metric-value">{total_assessments}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Diabetes Assessments</div>
        <div class="metric-value">{diabetes_count}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Heart Disease Assessments</div>
        <div class="metric-value">{heart_count}</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- HEALTH ASSESSMENTS ----------------

st.markdown(
    '<div class="section-title">Health Assessments</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="assessment-card">
        <div class="assessment-name">
            Diabetes Risk Assessment
        </div>
        <p class="assessment-description">
            Explore diabetes-related health factors using
            machine learning.
        </p>
        <div class="assessment-highlight">
            Personalised Risk Analysis
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="assessment-card">
        <div class="assessment-name">
            Heart Disease Risk Assessment
        </div>
        <p class="assessment-description">
            Explore heart health-related factors using
            machine learning.
        </p>
        <div class="assessment-highlight">
            Personalised Risk Analysis
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- ASSESSMENT CHART ----------------

st.markdown(
    '<div class="section-title">Assessment Statistics</div>',
    unsafe_allow_html=True
)

if total_assessments > 0:

    chart_data = pd.DataFrame({
        "Assessment Type": ["Diabetes", "Heart Disease"],
        "Number of Assessments": [diabetes_count, heart_count]
    })

    st.bar_chart(
        chart_data,
        x="Assessment Type",
        y="Number of Assessments",
        color="#70D4BA"
    )

else:
    st.info(
        "Complete your first health assessment to see "
        "your assessment statistics here."
    )

# ---------------- LATEST ACTIVITY ----------------

st.markdown(
    '<div class="section-title">Latest Activity</div>',
    unsafe_allow_html=True
)

if history:

    latest = history[0]

    latest_col1, latest_col2 = st.columns(2)

    with latest_col1:
        st.markdown("**Latest Assessment**")
        st.success(str(latest[0]))

    with latest_col2:
        st.markdown("**Assessment Date**")
        st.info(str(latest[2]))

else:
    st.info("No assessment activity available yet.")

# ---------------- RECENT HISTORY ----------------

st.markdown(
    '<div class="section-title">Recent Health Assessments</div>',
    unsafe_allow_html=True
)

if history:

    history_df = pd.DataFrame(
        history[:5],
        columns=["Assessment Type", "Prediction", "Date"]
    )

    st.dataframe(
        history_df,
        width="stretch",
        hide_index=True
    )
    csv_data = history_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Assessment History",
        data=csv_data,
        file_name="MediPredict_Assessment_History.csv",
        mime="text/csv",
        width="stretch"
    )

else:

    st.info(
        "You haven't completed any health assessments yet. "
        "Your assessment history will appear here."
    )

# ---------------- DISCLAIMER ----------------

st.markdown("""
<div style="text-align:center;
color:#A8C4BC;
font-size:12px;
margin-top:45px;">

MediPredict+ | Intelligent Healthcare Risk Assessment

<br><br>

For educational purposes only. Predictions are not medical diagnoses.

</div>
""", unsafe_allow_html=True)
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)