import streamlit as st
import pickle
import pandas as pd
import json
import sklearn

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="centered"
)

# --------------------------------
# CHECK SCIKIT-LEARN VERSION
# --------------------------------

st.write("Scikit-learn version:", sklearn.__version__)

# --------------------------------
# LOAD TRAINED MODEL
# --------------------------------

try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)

    st.success("Model loaded successfully!")

except Exception as e:
    st.error("Model loading failed!")
    st.exception(e)
    st.stop()

# --------------------------------
# LOAD COLUMN NAMES
# --------------------------------

try:
    with open("columns.json", "r") as f:
        columns = json.load(f)

except Exception as e:
    st.error("Unable to load columns.json")
    st.exception(e)
    st.stop()

# --------------------------------
# APPLICATION TITLE
# --------------------------------

st.title("Customer Churn Prediction")

st.write(
    "Enter customer details to predict "
    "whether the customer is likely to churn."
)

# --------------------------------
# CREATE INPUT DATAFRAME
# --------------------------------

input_data = pd.DataFrame(
    [[0] * len(columns)],
    columns=columns
)

# --------------------------------
# CUSTOMER INPUTS
# --------------------------------

tenure = st.slider(
    "Tenure (months)",
    0,
    72,
    12
)

monthly = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=50.0,
    step=1.0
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

tech_support = st.selectbox(
    "Tech Support",
    ["Yes", "No"]
)

online_sec = st.selectbox(
    "Online Security",
    ["Yes", "No"]
)

# --------------------------------
# CATEGORICAL ENCODING FUNCTION
# --------------------------------

def set_val(col):
    if col in input_data.columns:
        input_data.loc[0, col] = 1

# --------------------------------
# NUMERICAL VALUES
# --------------------------------

if "tenure" in columns:
    input_data.loc[0, "tenure"] = tenure

if "MonthlyCharges" in columns:
    input_data.loc[0, "MonthlyCharges"] = monthly

# --------------------------------
# CONTRACT ENCODING
# --------------------------------

if contract == "One year":
    set_val("Contract_One year")

elif contract == "Two year":
    set_val("Contract_Two year")

# --------------------------------
# INTERNET SERVICE ENCODING
# --------------------------------

if internet == "Fiber optic":
    set_val("InternetService_Fiber optic")

elif internet == "No":
    set_val("InternetService_No")

# --------------------------------
# PAYMENT METHOD ENCODING
# --------------------------------

if payment == "Mailed check":
    set_val("PaymentMethod_Mailed check")

elif payment == "Bank transfer (automatic)":
    set_val("PaymentMethod_Bank transfer (automatic)")

elif payment == "Credit card (automatic)":
    set_val("PaymentMethod_Credit card (automatic)")

# --------------------------------
# TECH SUPPORT ENCODING
# --------------------------------

if tech_support == "Yes":
    set_val("TechSupport_Yes")

# --------------------------------
# ONLINE SECURITY ENCODING
# --------------------------------

if online_sec == "Yes":
    set_val("OnlineSecurity_Yes")

# --------------------------------
# PREDICTION
# --------------------------------

if st.button("Predict"):

    if tenure == 0 or monthly == 0:

        st.warning(
            "Please enter valid customer details."
        )

    else:

        try:
            st.subheader("Customer Details")

            st.dataframe(input_data)

            # Predict customer churn
            result = model.predict(input_data)

            st.subheader("Prediction Result")

            if result[0] == 1:

                st.error(
                    "Customer is likely to churn."
                )

            else:

                st.success(
                    "Customer is likely to stay."
                )

            # Prediction probability
            if hasattr(model, "predict_proba"):

                probability = model.predict_proba(
                    input_data
                )[0][1]

                st.metric(
                    "Churn Probability",
                    f"{probability * 100:.2f}%"
                )

        except Exception as e:

            st.error("Prediction failed!")
            st.exception(e)
