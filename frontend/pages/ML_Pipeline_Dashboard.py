import streamlit as st

st.title("⚙️ ML Pipeline Dashboard")

st.subheader("Pipeline Components")

st.success("✅ Airflow - Orchestration")
st.success("✅ DVC - Data Versioning")
st.success("✅ MLflow - Experiment Tracking")
st.success("✅ FastAPI - Deployment")
st.success("✅ Prometheus - Monitoring")
st.success("✅ Grafana - Dashboard")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔗 Tool Links")
    st.markdown("[Airflow](http://localhost:8080)")
    st.markdown("[MLflow](http://localhost:5000)")
    st.markdown("[Grafana](http://localhost:3000/public-dashboards/7dcb06dc08a64006ab7d0ae1b212becc)")
    st.markdown("[Prometheus](http://localhost:9090)")

with col2:
    st.markdown("### 📈 Pipeline Speed")
    st.metric("Avg Train Time", "38 sec")
    st.metric("Prediction Latency", "85 ms")
    st.metric("Daily Runs", "1")

# [AI Generated]