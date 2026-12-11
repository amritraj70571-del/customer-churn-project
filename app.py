
import streamlit as st
import pickle
import pandas as pd
import json

# Page configuration
st.set_page_config(
    page_title="Churn Prediction",
    layout="centered"
)

# Load model
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

except Exception as e:
    st.error("Model loading failed!")
    st.exception(e)
    st.stop()

# Load columns
with open("columns.json", "r") as f:
    columns = json.load(f)

st.title("Customer Churn Prediction")
st.write("Predict whether a customer is likely to leave.")

# Input DataFrame
input_data = pd.DataFrame(
    [[0] * len(columns)],
    columns=columns
)

# Customer inputs
tenure = st.slider("Tenure (months)", 0, 72, 12)

monthly = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=50.0
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

internet = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

payment = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

tech_support = st.selectbox("Tech Support", ["Yes", "No"])
online_sec = st.selectbox("Online Security", ["Yes", "No"])

# Helper function
def set_val(col):
    if col in input_data.columns:
        input_data.loc[0, col] = 1

# Numerical values
if "tenure" in columns:
    input_data.loc[0, "tenure"] = tenure

if "MonthlyCharges" in columns:
    input_data.loc[0, "MonthlyCharges"] = monthly

# Contract encoding
if contract == "One year":
    set_val("Contract_One year")
elif contract == "Two year":
    set_val("Contract_Two year")

# Internet encoding
if internet == "Fiber optic":
    set_val("InternetService_Fiber optic")
elif internet == "No":
    set_val("InternetService_No")

# Payment encoding
if payment == "Mailed check":
    set_val("PaymentMethod_Mailed check")
elif payment == "Bank transfer (automatic)":
    set_val("PaymentMethod_Bank transfer (automatic)")
elif payment == "Credit card (automatic)":
    set_val("PaymentMethod_Credit card (automatic)")

# Other categorical values
if tech_support == "Yes":
    set_val("TechSupport_Yes")

if online_sec == "Yes":
    set_val("OnlineSecurity_Yes")

# Prediction
if st.button("Predict"):

    if tenure == 0 or monthly == 0:
        st.warning("Please enter valid customer details.")

    else:
        try:
            st.subheader("Customer Details")
            st.dataframe(input_data)

            result = model.predict(input_data)

            if result[0] == 1:
                st.error("Customer will churn.")
            else:
                st.success("Customer will stay.")

            if hasattr(model, "predict_proba"):
                probability = model.predict_proba(input_data)[0][1]
                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )

        except Exception as e:
            st.error("Prediction failed!")
            st.exception(e)
