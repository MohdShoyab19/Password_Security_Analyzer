import os
import streamlit as st
from modules.security import check_password_security
from modules.ml_model import predict_password_ml
from modules.analytics import render_analytics_dashboard

# Cross-platform base directory path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data.csv")

st.set_page_config(page_title="Password Security Analyzer", layout="wide")
st.title("🔐 Intelligent Password Security Analyzer")
st.write("Real-time password security analysis system.")

# Initialize Streamlit Session State
if "saved_pwd" not in st.session_state:
    st.session_state.saved_pwd = ""

st.sidebar.title("Navigation")
choice = st.sidebar.radio("Go to:", ["Password Tester", "Analytics Dashboard"])

if choice == "Password Tester":
    st.header("Password Testing Panel")

    def update_pwd():
        st.session_state.saved_pwd = st.session_state.pwd_widget

    pwd = st.text_input(
        "Enter password to test:",
        value=st.session_state.saved_pwd,
        type="password",
        key="pwd_widget",
        on_change=update_pwd
    )

    if pwd:
        # Security Module function call
        status, score, tips = check_password_security(pwd)

        st.subheader("Rule-Based Analysis Results")

        # 5-point score bar
        st.progress(score / 5.0)

        # Color feedback according to status output
        if status == "Weak":
            st.error(f"Strength: Weak ({score}/5)")
        elif status == "Medium":
            st.warning(f"Strength: Medium ({score}/5)")
        else:
            st.success(f"Strength: Strong ({score}/5)")

        # Render Suggestions
        if tips:
            st.markdown("**Recommendations:**")
            for tip in tips:
                st.write(f"- {tip}")

        # Machine Learning Analysis
        st.subheader("Machine Learning Analysis Results")

        # Function Call
        ml_result = predict_password_ml(pwd)

        # ML Visual Output
        if ml_result == "Weak":
            st.error("ML Security Prediction: Weak Password")
        elif ml_result == "Medium":
            st.warning("ML Security Prediction: Medium Password")
        else:
            st.success("ML Security Prediction: Strong Password")

elif choice == "Analytics Dashboard":
    st.header("Analytics Visualizations")
    render_analytics_dashboard()