import streamlit as st
import pickle
import pandas as pd
import json

model = pickle.load(open("model.pkl", "rb"))

with open("columns.json", "r") as f:
    columns = json.load(f)

st.set_page_config(page_title="Churn Prediction", layout="centered")

st.title("Customer Churn Prediction")

# empty input row
input_data = pd.DataFrame([0]*len(columns)).T
input_data.columns = columns

# inputs
tenure = st.slider("Tenure (months)", 0, 72)
monthly = st.number_input("Monthly Charges")

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
payment = st.selectbox("Payment Method", [
    "Electronic check",
    "Mailed check",
    "Bank transfer (automatic)",
    "Credit card (automatic)"
])
tech_support = st.selectbox("Tech Support", ["Yes", "No"])
online_sec = st.selectbox("Online Security", ["Yes", "No"])

# fill numeric
if "tenure" in input_data.columns:
    input_data["tenure"] = tenure

if "MonthlyCharges" in input_data.columns:
    input_data["MonthlyCharges"] = monthly

# helper
def set_val(col):
    if col in input_data.columns:
        input_data[col] = 1

# encoding
if contract == "One year":
    set_val("Contract_One year")
elif contract == "Two year":
    set_val("Contract_Two year")

if internet == "Fiber optic":
    set_val("InternetService_Fiber optic")
elif internet == "No":
    set_val("InternetService_No")

if payment == "Mailed check":
    set_val("PaymentMethod_Mailed check")
elif payment == "Bank transfer (automatic)":
    set_val("PaymentMethod_Bank transfer (automatic)")
elif payment == "Credit card (automatic)":
    set_val("PaymentMethod_Credit card (automatic)")

if tech_support == "Yes":
    set_val("TechSupport_Yes")

if online_sec == "Yes":
    set_val("OnlineSecurity_Yes")

# prediction
if st.button("Predict"):

    if tenure == 0 or monthly == 0:
        st.warning("Please enter valid customer details")
    else:
        st.write(input_data)

        result = model.predict(input_data)

        if result[0] == 1:
            st.error("Customer will churn")
        else:
            st.success("Customer will stay")