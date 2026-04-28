import streamlit as st

st.set_page_config(
    page_title="Smart Car Price Estimator",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Smart Car Price Estimation System")

st.markdown("""
Welcome to the AI-powered used car valuation platform.

### Features:
✅ Predict fair selling price  
✅ Compare based on market trends  
✅ Transparent AI pricing  
✅ ML Pipeline Monitoring

Use the sidebar to navigate.
""")

# import streamlit as st
# import requests
# # from utils import load_config

# # CONFIG = load_config()
# # BACKEND_URI = CONFIG["backend"]["uri"]

# st.title("🚗 Smart Car Price Estimator")

# # Creating layout columns for a cleaner look
# col1, col2 = st.columns(2)

# with col1:
#     company = st.text_input("Company (Make)", placeholder="e.g. Toyota")
#     model_name = st.text_input("Model Name", placeholder="e.g. Corolla")
#     year = st.number_input("Year", min_value=1900, max_value=2025, value=2015)
#     kms_driven = st.number_input("KM's Driven", min_value=0, value=50000)

# with col2:
#     fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "Hybrid", "Electric"])
#     transmission = st.selectbox("Transmission", ["Manual", "Automatic"])
#     condition = st.selectbox("Condition", ["New", "Used", "Excellent", "Good", "Fair"])

# registration_city = st.text_input("Registration City")
# seller_location = st.text_input("Seller Location")

# if st.button("Predict Price"):
#     # The payload keys must match the attributes your FastAPI 'data' object expects
#     payload = {
#         "company": company,
#         "model_name": model_name,
#         "year": year,
#         "kms_driven": kms_driven,
#         "fuel_type": fuel_type,
#         "registration_city": registration_city,
#         "transmission": transmission,
#         "condition": condition,
#         "seller_location": seller_location
#     }

#     try:
#         # Use 'backend' as the hostname because they are in the same Docker network
#         res = requests.post(f"http://backend:8000/predict", json=payload)
        
#         if res.status_code == 200:
#             prediction = res.json()
#             # Assuming the backend returns {"prediction": 12345}
#             st.success(prediction)
#         else:
#             st.error(f"Error: {res.json().get('detail', 'Unknown error')}")
            
#     except Exception as e:
#         st.error(f"Could not connect to backend: {e}")



# import streamlit as st
# import requests

# st.title("📦 Smart Product Price Estimator")

# title = st.text_input("Product Title")
# desc = st.text_area("Description")
# cat = st.selectbox("Category", ["Electronics", "Cars", "Mobiles"])
# loc = st.text_input("Location")

# if st.button("Predict Price"):

#     payload = {
#         "title": title,
#         "description": desc,
#         "category": cat,
#         "location": loc
#     }

#     res = requests.post("http://backend:8000/predict", json=payload)

#     st.success(res.json())