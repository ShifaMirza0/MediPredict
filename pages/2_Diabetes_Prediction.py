import streamlit as st
import json

from models.diabetes_model import predict_diabetes
from database import save_assessment


st.set_page_config(
    page_title="Diabetes Prediction",
    page_icon="🩺",
    layout="wide"
)


# Check login
if not st.session_state.get("logged_in", False):
    st.warning("Please login to access this page.")
    st.stop()


# Page styling
st.markdown("""
<style>
.stApp {
    background-color: #EAF2EF;
    color: #26352F !important;
}

h1, h2, h3 {
    color: #26352F !important;
    font-weight: 700 !important;
}

div[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #D5E3DE;
}

.stButton button {
    background-color: #278C7B;
    color: white;
    border-radius: 8px;
}

label,
.stMarkdown p,
.stMarkdown span {
    color: #34443B !important;
}

[data-testid="stWidgetLabel"] p {
    color: #34443B !important;
    font-weight: 600 !important;
}

.stNumberInput input {
    color: #26352F !important;
}
</style>
""", unsafe_allow_html=True)


st.title("Diabetes Risk Assessment")

st.write(
    "Enter the health measurements below to calculate "
    "an estimated diabetes risk."
)

st.info(
    "This tool is an educational project prototype. "
    "Its predictions are not medical diagnoses."
)


# Input form
with st.form("diabetes_form"):

    st.subheader("Patient Information")

    col1, col2 = st.columns(2)

    with col1:

        pregnancies = st.number_input(
            "Number of Pregnancies",
            min_value=0,
            max_value=20,
            value=0
        )

        glucose = st.number_input(
            "Glucose Level (mg/dL)",
            min_value=0,
            max_value=300,
            value=120
        )

        blood_pressure = st.number_input(
            "Blood Pressure (mm Hg)",
            min_value=0,
            max_value=200,
            value=70
        )

        skin_thickness = st.number_input(
            "Skin Thickness (mm)",
            min_value=0,
            max_value=100,
            value=20
        )

    with col2:

        insulin = st.number_input(
            "Insulin Level (mu U/ml)",
            min_value=0,
            max_value=900,
            value=80
        )

        bmi = st.number_input(
            "BMI",
            min_value=0.0,
            max_value=80.0,
            value=25.0
        )

        diabetes_pedigree = st.number_input(
            "Diabetes Pedigree Function",
            min_value=0.0,
            max_value=3.0,
            value=0.5
        )

        age = st.number_input(
            "Age",
            min_value=21,
            max_value=120,
            value=30
        )

    submitted = st.form_submit_button(
        "Predict Diabetes Risk",
        width="stretch"
    )


# Prediction
if submitted:

    input_data = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "BloodPressure": blood_pressure,
        "SkinThickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "DiabetesPedigreeFunction": diabetes_pedigree,
        "Age": age
    }

    try:

        with st.spinner("Analyzing health measurements..."):

            prediction, probability = predict_diabetes(
                list(input_data.values())
            )

        if prediction == 1:
            result = "Higher estimated risk"
        else:
            result = "Lower estimated risk"

        st.divider()
        st.subheader("Prediction Result")

        if prediction == 1:
            st.warning(result)
        else:
            st.success(result)

        st.metric(
            "Model-estimated probability",
            f"{probability * 100:.2f}%"
        )

        save_assessment(
            st.session_state.user_id,
            "Diabetes",
            json.dumps(input_data),
            result
        )

        st.success("Assessment saved successfully!")

        st.caption(
            "This probability is a model estimate, not an individual's "
            "confirmed medical risk."
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")