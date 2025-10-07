# -------------------- IMPORT LIBRARIES --------------------
import streamlit as st
import pandas as pd
import pickle

# -------------------- LOAD MODEL --------------------
with open('PRICE_PREDICTION.pkl', 'rb') as file:
    loaded_model = pickle.load(file)

# -------------------- APP TITLE --------------------
st.title("🏠 House Price Prediction Dashboard")
st.write("Enter the details of your house below to predict its estimated price.")

# -------------------- CREATE INPUT COLUMNS --------------------
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    bedrooms = st.number_input("Number of Bedrooms", min_value=0, value=3)
    bathrooms = st.number_input("Number of Bathrooms", min_value=0, value=2)
    living_area = st.number_input("Living Area (sqft)", min_value=0, value=1800)
    lot_area = st.number_input("Lot Area (sqft)", min_value=0, value=5000)

with col2:
    floors = st.number_input("Number of Floors", min_value=1, value=2)
    waterfront = st.selectbox("Waterfront Present", [0, 1])
    views = st.number_input("Number of Views", min_value=0, value=1)
    condition = st.number_input("Condition of the House (1-5)", min_value=1, value=3)

with col3:
    grade = st.number_input("Grade of the House (1-13)", min_value=1, value=7)
    area_excl_basement = st.number_input("Area of House (Excl. Basement)", min_value=0, value=1500)
    area_basement = st.number_input("Area of Basement", min_value=0, value=300)
    built_year = st.number_input("Built Year", min_value=1800, value=2025)

with col4:
    renovation_year = st.number_input("Renovation Year", min_value=0, value=2001)
    postal_code = st.number_input("Postal Code", min_value=0, value=98105)
    latitude = st.number_input("Lattitude", value=47.6397)  # match trained model
    longitude = st.number_input("Longitude", value=-122.1285)

with col5:
    living_area_renov = st.number_input("Living Area (After Renovation)", min_value=0, value=180)
    lot_area_renov = st.number_input("Lot Area (After Renovation)", min_value=0, value=500)
    schools_nearby = st.number_input("Number of Schools Nearby", min_value=0, value=3)
    distance_airport = st.number_input("Distance from Airport (km)", min_value=0.0, value=30.5)

# -------------------- COMBINE INPUTS INTO DATAFRAME --------------------
new_data = pd.DataFrame({
    'number of bedrooms': [bedrooms],
    'number of bathrooms': [bathrooms],
    'living area': [living_area],
    'lot area': [lot_area],
    'number of floors': [floors],
    'waterfront present': [waterfront],
    'number of views': [views],
    'condition of the house': [condition],
    'grade of the house': [grade],
    'Area of the house(excluding basement)': [area_excl_basement],
    'Area of the basement': [area_basement],
    'Built Year': [built_year],
    'Renovation Year': [renovation_year],
    'Postal Code': [postal_code],
    'Lattitude': [latitude],
    'Longitude': [longitude],
    'living_area_renov': [living_area_renov],
    'lot_area_renov': [lot_area_renov],
    'Number of schools nearby': [schools_nearby],
    'Distance from the airport': [distance_airport]
})

# -------------------- SHOW INPUT DATA --------------------
st.subheader("Input Summary")
st.dataframe(new_data)

# -------------------- PREDICT BUTTON --------------------
if st.button("Predict House Price"):
    try:
        predicted_price = loaded_model.predict(new_data)
        st.success(f"🏡 Predicted House Price: ${predicted_price[0]:,.2f}")
    except ValueError as e:
        st.error("⚠️ Error: Input features do not match the model format.")
        st.text(str(e))
