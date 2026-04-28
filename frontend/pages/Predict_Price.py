import streamlit as st
import requests

st.title("🚘 Predict Used Car Price")

with st.form("predict_form"):

    col1, col2 = st.columns(2)

    with col1:
        company = st.selectbox("Company", ["Toyota","Honda","Suzuki","Hyundai","Kia"])
        model_name = st.text_input("Model")
        year = st.slider("Year", 1995, 2026, 2018)
        kms_driven = st.number_input("KM Driven", 0, 500000, 50000)

    with col2:
        fuel_type = st.selectbox("Fuel Type", ["Petrol","Diesel","Hybrid","Electric"])
        transmission = st.selectbox("Transmission", ["Manual","Automatic"])
        condition = st.selectbox("Condition", ["Excellent","Good","Fair","Used"])
        registration_city = st.text_input("Registration City")

    seller_location = st.text_input("Seller Location")

    submitted = st.form_submit_button("Predict Price")

if submitted:

    if model_name.strip() == "":
        st.warning("Please enter model name.")
        st.stop()

    payload = {
        "company": company,
        "model_name": model_name,
        "year": year,
        "kms_driven": kms_driven,
        "fuel_type": fuel_type,
        "registration_city": registration_city,
        "transmission": transmission,
        "condition": condition,
        "seller_location": seller_location
    }

    try:
        res = requests.post("http://backend:8000/predict", json=payload)

        if res.status_code == 200:
            pred = res.json()["predicted_price"]

            st.success("Prediction Successful")

            
            st.metric("Estimated Price", f"₹ {pred:,.0f}")

            st.metric("Suggested Range", f"₹ {pred*0.95:,.0f} - ₹ {pred*1.05:,.0f}")

        else:
            st.error("Prediction failed.")

    except Exception as e:
        st.error(str(e))

# [Generated with the help of AI]