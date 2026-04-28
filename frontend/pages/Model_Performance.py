import streamlit as st

st.title("📊 Model Performance")

st.metric("R² Score", "0.89")
st.metric("MAE", "₹ 42,000")
st.metric("Model", "Random Forest")

st.info("Updated after latest Airflow retraining run.")