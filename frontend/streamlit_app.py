import streamlit as st
import requests

# Page config
st.set_page_config(page_title="Travel Price Predictor", page_icon="✈️", layout="wide")

# Title
st.markdown("<h1 style='text-align: center;'>✈️ Travel Price Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Predict hotel prices based on travel details</p>", unsafe_allow_html=True)

st.divider()

# Layout with columns
col1, col2, col3 = st.columns(3)

with col1:
    distance = st.number_input("📏 Distance", min_value=0, value=500)
    age = st.slider("👤 Age", 18, 80, 30)

with col2:
    gender = st.selectbox("⚧ Gender", ["Male", "Female"])
    travel_month = st.selectbox("📅 Travel Month", list(range(1, 13)))

with col3:
    day_of_week = st.selectbox("📆 Day of Week", list(range(0, 7)))
    agency = st.selectbox("🏢 Agency (encoded)", list(range(0, 10)))
    route = st.selectbox("🛣 Route (encoded)", list(range(0, 50)))

# Convert categorical inputs
gender_val = 1 if gender == "Male" else 0

st.divider()

# Center button
if st.button("🚀 Predict Price", use_container_width=True):

    # url = "http://127.0.0.1:64116/predict"
    url = "http://travel-api-service:8000/predict"

    data = {
        "distance": distance,
        "agency": agency,
        "gender": gender_val,
        "age": age,
        "travel_month": travel_month,
        "day_of_week": day_of_week,
        "route": route
    }

    with st.spinner("Predicting..."):
        response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        
        st.success("✅ Prediction Successful!")
        
        st.markdown(
            f"""
            <div style="
                background-color:#1f77b4;
                padding:20px;
                border-radius:10px;
                text-align:center;
                color:white;
                font-size:24px;">
                💰 Predicted Price: ₹ {result['predicted_price']:.2f}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.error("❌ Error in prediction")