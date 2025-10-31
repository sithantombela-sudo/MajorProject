import streamlit as st
import pandas as pd
from joblib import load

st.title("Car Price Prediction App")
st.header("Enter Car Details Below")

# --- User Inputs ---
brand = st.text_input("Select Car Brand", placeholder="e.g. Toyota, Maruti, Honda")
model = st.text_input("Select Car Model", placeholder="e.g. Corolla, Swift, City")
seller_type = st.selectbox("Select Seller Type", ["Dealer", "Individual", "Trustmark Dealer"])
fuel_type = st.selectbox("Select Fuel Type", ["Petrol", "Diesel", "CNG", "LPG", "Electric"])
engine = st.number_input("Select Engine (in CC)", min_value=500.0, max_value=2157.0, step=50.0)
seats = st.selectbox("Select Number of Seats", options=[2, 4, 5, 6, 7, 8])
km_driven = st.slider("Select Kilometers Driven", min_value=0, max_value=130000, step=1000)
transmission_type = st.selectbox("Select Transmission Type", ["Manual", "Automatic"])
mileage = st.number_input("Select Mileage (kmpl)", min_value=8.5, max_value=30.48, step=0.5)
max_power = st.number_input("Select Max Power (bhp)", min_value=38.4, max_value=181.04, step=1.0)
vehicle_age = st.number_input("Select Vehicle Age (in years)", min_value=0, max_value=14, step=1)

# --- Prediction Button ---
predict_clicked = st.button("Predict Car Price")

if predict_clicked:
    try:
        # Load the trained pipeline
        pipeline = load(r"CarApp\Model_Development\car_price_prediction_pipeline.joblib")

        # --- Prepare Input Data ---
        input_df = pd.DataFrame({
            'brand': [brand],
            'model': [model],
            'seller_type': [seller_type],
            'fuel_type': [fuel_type],
            'engine': [engine],
            'seats': [seats],
            'km_driven': [km_driven],
            'transmission_type': [transmission_type],
            'mileage': [mileage],
            'max_power': [max_power],
            'vehicle_age': [vehicle_age]
        })

    
        from category_encoders import TargetEncoder
        encoder = TargetEncoder(cols=['brand','model','seller_type','fuel_type','transmission_type'])
        input_df = encoder.fit_transform(input_df, [0]*len(input_df))  # dummy y

        # --- Predict ---
        prediction = pipeline.predict(input_df)
        price = round(prediction[0], 2)

        st.success(f"The predicted price of this car is approximately **R{price:,}**")

    except Exception as e:
        st.error(f"An error occurred while predicting: {e}")
