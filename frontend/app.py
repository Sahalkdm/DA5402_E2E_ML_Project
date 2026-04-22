import streamlit as st
import requests

st.title("📦 Smart Product Price Estimator")

title = st.text_input("Product Title")
desc = st.text_area("Description")
cat = st.selectbox("Category", ["Electronics", "Cars", "Mobiles"])
loc = st.text_input("Location")

if st.button("Predict Price"):

    payload = {
        "title": title,
        "description": desc,
        "category": cat,
        "location": loc
    }

    res = requests.post("http://backend:8000/predict", json=payload)

    st.success(res.json())