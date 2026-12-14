import streamlit as st
import json

from models.heart_model import predict_heart_disease
from database import save_assessment


st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="🩺",
    layout="wide"
)


# ---------------- LOGIN CHECK ----------------

if not st.session_state.get("logged_in", False):
    st.warning("Please login to access this page.")
    st.stop()


# ---------------- PAGE STYLING ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #EAF2EF;
    color: #26352F !important;
}

/* Headings */
h1, h2, h3 {
    color: #26352F !important;
    font-weight: 700 !important;
}

/* Form container */
div[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #D5E3DE;
}

/* Input fields */
.stNumberInput input,
[data-baseweb="input"] input {
    background-color: #2B2B2B !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border-radius: 7px !important;
}

/* Dropdown boxes */
[data-baseweb="select"] > div {
    background-color: #2B2B2B !important;
    color: #FFFFFF !important;
}

/* Dropdown selected text */
[data-baseweb="select"] input,
[data-baseweb="select"] div,
[data-baseweb="select"] span {
    color: #FFFFFF !important;
}

/* Labels */
label,
[data-testid="stWidgetLabel"] p {
    color: #34443B !important;
    font-weight: 600 !important;
}

/* Paragraphs */
.stMarkdown p {
    color: #34443B !important;
}

/* Form button */
.stButton button,
[data-testid="stFormSubmitButton"] button {
    background-color: #278C7B !important;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

/* Information box */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE TITLE ----------------

st.title("Heart Disease Risk Assessment")

st.write(
    "Enter the health measurements below to calculate "
    "an estimated heart disease risk."
)

st.info(
    "This tool is an educational project prototype. "
    "Its predictions are not medical diagnoses."
)


# ---------------- INPUT FORM ----------------

with st.form("heart_disease_form"):

    st.subheader("Patient Information")

    col1, col2 = st.columns(2)

    with col1:

        age = st.number_input(
            "Age (years)",
            min_value=1,
            max_value=120,
            value=45
        )

        sex = st.selectbox(
            "Sex",
            options=[0, 1],
            format_func=lambda x: "Female" if x == 0 else "Male"
        )

        cp = st.selectbox(
            "Chest Pain Type",
            options=[1, 2, 3, 4],
            format_func=lambda x: {
                1: "Typical Angina",
                2: "Atypical Angina",
                3: "Non-Anginal Pain",
                4: "Asymptomatic"
            }[x]
        )

        trestbps = st.number_input(
            "Resting Blood Pressure (mm Hg)",
            min_value=50,
            max_value=250,
            value=120
        )

        chol = st.number_input(
            "Serum Cholesterol (mg/dL)",
            min_value=50,
            max_value=700,
            value=200
        )

        fbs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dL",
            options=[0, 1],
            format_func=lambda x: "No" if x == 0 else "Yes"
        )

        restecg = st.selectbox(
            "Resting ECG Result",
            options=[0, 1, 2]
        )

    with col2:

        thalach = st.number_input(
            "Maximum Heart Rate Achieved",
            min_value=50,
            max_value=250,
            value=150
        )

        exang = st.selectbox(
            "Exercise Induced Angina",
            options=[0, 1],
            format_func=lambda x: "No" if x == 0 else "Yes"
        )

        oldpeak = st.number_input(
            "ST Depression (Oldpeak)",
            min_value=0.0,
            max_value=10.0,
            value=1.0,
            step=0.1
        )

        slope = st.selectbox(
            "Slope of Peak Exercise ST Segment",
            options=[1, 2, 3]
        )

        ca = st.selectbox(
            "Number of Major Vessels",
            options=[0, 1, 2, 3]
        )

        thal = st.selectbox(
            "Thalassemia",
            options=[3, 6, 7],
            format_func=lambda x: {
                3: "Normal",
                6: "Fixed Defect",
                7: "Reversible Defect"
            }[x]
        )

    submitted = st.form_submit_button(
        "Predict Heart Disease Risk",
        width="stretch"
    )


# ---------------- PREDICTION ----------------

if submitted:

    input_data = {
        "Age": age,
        "Sex": sex,
        "Chest Pain Type": cp,
        "Resting Blood Pressure": trestbps,
        "Cholesterol": chol,
        "Fasting Blood Sugar": fbs,
        "Resting ECG": restecg,
        "Maximum Heart Rate": thalach,
        "Exercise Induced Angina": exang,
        "Oldpeak": oldpeak,
        "Slope": slope,
        "Major Vessels": ca,
        "Thalassemia": thal
    }

    try:

        with st.spinner("Analyzing health measurements..."):

            prediction, probability = predict_heart_disease(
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

        # Save assessment
        save_assessment(
            st.session_state.user_id,
            "Heart Disease",
            json.dumps(input_data),
            result
        )

        st.success("Assessment saved successfully!")

        st.caption(
            "This probability is a model estimate, not a confirmed "
            "medical diagnosis. This model is for educational use only."
        )

    except Exception as e:

        st.error(f"Something went wrong: {e}")