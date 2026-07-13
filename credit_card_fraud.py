import joblib
import streamlit as st
import pandas as pd

model = joblib.load("credit_card.pkl")
scaler = joblib.load("credit_scaler.pkl")

st.title("Credit Card Fraud Detection Model")

time = st.number_input("Time",0,200000)
amount = st.number_input("Amount",0,100000)

inputs = {}

for i in range(1, 29):
    inputs[f"V{i}"] = st.number_input(f"V{i}")

if st.button("Predict"):

    data = {
        "Time" : time,
         **inputs,
        "Amount" : amount,
    }

    df = pd.DataFrame([data])
    scaler_col = ["Amount","Time"]
    df[scaler_col] = scaler.transform(df[scaler_col])
    prediction = model.predict(df)
    if prediction[0] == 1:
        st.error("🚨 Fraudulent Transaction Detected")
    else:
        st.success("✅ Legitimate Transaction")




