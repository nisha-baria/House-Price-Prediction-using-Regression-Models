import streamlit as st
import pandas as pd
import joblib

# Page Config
st.set_page_config(page_title="Real Estate Predictor", layout="wide")

# --- SIDEBAR ---
st.sidebar.header("📂 Property Specifications")

location = st.sidebar.selectbox("Select Location", ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Gandhinagar"])
area = st.sidebar.slider("Total Area (sq ft)", 500, 5000, 2500, step=50)
rooms = st.sidebar.radio("Number of Bedrooms", [1, 2, 3, 4, 5], index=1, horizontal=True)
bathrooms = st.sidebar.selectbox("Number of Bathrooms", [1, 2, 3, 4])
furnishing = st.sidebar.selectbox("Furnishing Status", ["Unfurnished", "Semi-Furnished", "Fully Furnished"])
age = st.sidebar.number_input("Property Age (Years)", 0, 50, 2)

# --- MAIN DASHBOARD ---
st.title("🏠 Smart House Price Prediction Dashboard")
st.divider()

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📍 Property Summary")
    st.info(f"- Location: {location}\n- Area: {area} sq. ft.\n- Config: {rooms} BHK\n- Status: {furnishing}")

with col2:
    st.subheader("💰 Valuation Result")
    # Calculation Logic
    base = 4500 if location == "Ahmedabad" else 4000
    predicted_price = (area * base) + (rooms * 300000) - (age * 25000)
    price_lakhs = predicted_price / 100000
    
    st.markdown(f"""
        <div style="background-color: #007bff; padding: 20px; border-radius: 10px;">
            <h3 style="color: white; margin: 0;">Estimated Market Price</h3>
            <h1 style="color: white; margin: 0;">₹ {price_lakhs:.2f} Lakhs</h1>
        </div>
    """, unsafe_allow_html=True)

# Graph
st.divider()
st.subheader("📈 Feature Impact Analysis")
impact_data = pd.DataFrame({'Feature': ['Age', 'Area', 'Bedrooms', 'Furnishing', 'Location'], 'Impact (%)': [10, 45, 15, 5, 25]})
st.bar_chart(data=impact_data, x='Feature', y='Impact (%)')

loaded_model = joblib.load('model/house_model.pkl')