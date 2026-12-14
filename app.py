import textwrap
import streamlit as st

from database import (
    initialize_database,
    register_user,
    login_user
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MediPredict",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

initialize_database()

# ---------------- SESSION STATE ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "username" not in st.session_state:
    st.session_state.username = None


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Login and Register tabs */

.stTabs [data-baseweb="tab"] {
    color: #526A64 !important;
}

.stTabs [data-baseweb="tab"] p {
    color: #526A64 !important;
    font-weight: 600 !important;
}

.stTabs [aria-selected="true"] p {
    color: #168C78 !important;
}


/* LEFT PANEL */

.hero-box {
    min-height: 650px;
    padding: 55px 40px;
    border-radius: 18px;

    background:
    linear-gradient(
        180deg,
        rgba(5, 30, 31, 0.25),
        rgba(5, 30, 31, 0.92)
    ),
    linear-gradient(
        135deg,
        #547B72,
        #183E3E,
        #102A35
    );

    display: flex;
    flex-direction: column;
    justify-content: flex-end;

    color: white;
}

.hero-label {
    color: #76D6BD;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 2px;
}

.hero-title {
    font-size: 39px;
    font-weight: 700;
    line-height: 1.3;
    color: white;
}

.hero-description {
    font-size: 16px;
    color: #D1E1DD;
    line-height: 1.8;
}

/* BRAND */

.brand {
    text-align: center;
    color: white;
    font-size: 36px;
    font-weight: 800;
    margin-top: 35px;
    margin-bottom: 35px;
}

.brand span {
    color: #55C9B3;
}

/* LOGIN CARD */

/* LOGIN CARD */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(8, 48, 47, 0.35);
    border: 1px solid rgba(150, 190, 180, 0.20);
    border-radius: 12px;
    padding: 20px;
}

.login-heading {
    color: #DCEBE6;
    font-size: 27px;
    font-weight: 700;
}

.login-subtitle {
    color: #A8C4BC;
    font-size: 14px;
}

.stTextInput input {
    background: #FFFFFF !important;
    color: #173B3B !important;
    border-radius: 8px !important;
}

.stButton button {
    background: #54BDA9;
    color: #073A35;
    border-radius: 7px;
}

/* Login heading */

.login-heading {
    color: #173B3B !important;
    font-size: 28px;
    font-weight: 700;
}

/* Subtitle */

.login-subtitle {
    color: #687C75 !important;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Form background */

.st-key-login_card [data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
}

/* Labels */

.st-key-login_card label {
    color: #244B45 !important;
    font-weight: 600 !important;
}

/* Inputs */

.st-key-login_card input {
    background: #FFFFFF !important;
    color: #173B3B !important;
    border: 1px solid #CBDAD4 !important;
    border-radius: 8px !important;
}
/* INPUT FIELDS */

.stTextInput label {
    color: #425B56 !important;
    font-weight: 600;
}

.stTextInput input {
    background: #FFFFFF !important;
    border: 1px solid #D7E2DE !important;
    border-radius: 8px !important;
    color: #173B3B !important;
    height: 45px;
}

.stTextInput input:focus {
    border-color: #54C6B0 !important;
    box-shadow: 0 0 0 1px #54C6B0 !important;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    background: #54BDA9 !important;
    color: #073A35 !important;
    border: none !important;
    border-radius: 7px !important;
    height: 45px;
    font-weight: 700;
    width: 100%;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #3CA58F !important;
    color: white !important;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #526A64;
}

.stTabs [aria-selected="true"] {
    color: #168C78 !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #A8C4BC;
    font-size: 12px;
    margin-top: 25px;
}

@media(max-width: 768px) {

    .hero-box {
        min-height: 350px;
    }

    .hero-title {
        font-size: 29px;
    }

}

</style>
""", unsafe_allow_html=True)


# ---------------- LOGOUT ----------------

if st.session_state.logged_in:

    st.sidebar.title("MediPredict")

    st.sidebar.write(
        f"Welcome, {st.session_state.username}"
    )

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.username = None

        st.rerun()


# ---------------- MAIN LAYOUT ----------------

left, right = st.columns([1.05, 1])


# ---------------- LEFT PANEL ----------------


with left:

    hero_html = """
    <div class="hero-box">

        <p class="hero-label">YOUR HEALTH MATTERS</p>

        <h1 class="hero-title">
            Your Health,<br>
            Our Priority.
        </h1>

        <p class="hero-description">
            Discover meaningful health insights
            through intelligent risk assessment.
            <br><br>
            Making healthcare awareness
            smarter and more accessible.
        </p>

        <br>

        <p style="color:#79D6BC;font-size:14px;">
            ✦ Diabetes Risk Assessment
            <br><br>
            ✦ Heart Health Analysis
            <br><br>
            ✦ Personal Health Insights
        </p>

    </div>
    """

    st.html(hero_html)

# ---------------- RIGHT PANEL ----------------

with right:

    st.markdown("""
    <div class="brand">
        MediPredict<span>+</span>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):

        if st.session_state.logged_in:

            st.markdown(
                '<div class="login-heading">Welcome Back!</div>',
                unsafe_allow_html=True
            )

            st.success(
                f"Hello, {st.session_state.username}!"
            )

            st.write(
                "Your healthcare dashboard is ready."
            )

            st.info(
                "Use the navigation menu to access your health assessments."
            )

        else:

            st.markdown("""
            <div class="login-heading">
                Welcome Back
            </div>

            <div class="login-subtitle">
                Please sign in to your account
            </div>
            """, unsafe_allow_html=True)

            login_tab, register_tab = st.tabs(
                ["Login", "Register"]
            )


            # ---------------- LOGIN ----------------

            with login_tab:

                with st.form("login_form"):

                    username = st.text_input(
                        "Email or Username"
                    )

                    password = st.text_input(
                        "Password",
                        type="password"
                    )

                    submitted = st.form_submit_button(
                        "Login",
                        use_container_width=True
                    )

                    if submitted:

                        if username and password:

                            user = login_user(
                                username,
                                password
                            )

                            if user:

                                st.session_state.logged_in = True
                                st.session_state.user_id = user[0]
                                st.session_state.username = user[1]

                                st.rerun()

                            else:

                                st.error(
                                    "Invalid username or password."
                                )

                        else:

                            st.warning(
                                "Please enter your credentials."
                            )


            # ---------------- REGISTRATION ----------------

            with register_tab:

                with st.form("register_form"):

                    new_username = st.text_input(
                        "Choose Username"
                    )

                    new_password = st.text_input(
                        "Create Password",
                        type="password"
                    )

                    confirm_password = st.text_input(
                        "Confirm Password",
                        type="password"
                    )

                    submitted = st.form_submit_button(
                        "Create Account",
                        use_container_width=True
                    )

                    if submitted:

                        if not new_username or not new_password:

                            st.warning(
                                "Please fill all required fields."
                            )

                        elif len(new_password) < 8:

                            st.warning(
                                "Password must contain at least 8 characters."
                            )

                        elif new_password != confirm_password:

                            st.error(
                                "Passwords do not match."
                            )

                        else:

                            success = register_user(
                                new_username,
                                new_password
                            )

                            if success:

                                st.success(
                                    "Account created successfully! Please login."
                                )

                            else:

                                st.error(
                                    "Username already exists."
                                )


    # ---------------- FOOTER ----------------

    # ---------------- FOOTER ----------------

footer_html = """
<div class="footer">
    MediPredict | Intelligent Healthcare Risk Assessment
    <br><br>
    Your health information deserves care and protection.
</div>
"""

st.markdown(
    textwrap.dedent(footer_html),
    unsafe_allow_html=True
)


# ---------------- DISCLAIMER ----------------

st.markdown("""
<p style="text-align:center;
color:#A8C4BC;
font-size:11px;
margin-top:25px;">
For educational purposes only.
Predictions are not medical diagnoses.
</p>
""", unsafe_allow_html=True)