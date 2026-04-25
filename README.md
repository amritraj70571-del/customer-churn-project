# Customer Churn Prediction

## About this project

This project predicts whether a customer is likely to leave (churn) or stay with a company.
I built it using a telecom dataset and deployed it as a simple web app using Streamlit.

The idea is to understand customer behavior and use machine learning to make predictions.

---

## What I did

* Cleaned and prepared the dataset
* Converted categorical data into numeric form
* Trained a machine learning model (Random Forest)
* Saved the trained model
* Built a Streamlit app to take user input and show prediction

---

## How it works

You enter details like:

* tenure
* monthly charges
* contract type
* internet service

The app sends this data to the trained model and predicts:

* Customer will churn
* Customer will stay

---

## Tech used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## Project structure

```
customer-churn-project/
│
├── data/
├── train_model.py
├── model.pkl
├── columns.json
├── app.py
├── requirements.txt
└── README.md
```

---

## How to run

1. Install dependencies

```
pip install -r requirements.txt
```

2. Train the model

```
python train_model.py
```

3. Run the app

```
streamlit run app.py
```

---

## What I learned

* How to build an end-to-end ML project
* Data preprocessing and feature handling
* Model training and saving
* Deploying a simple ML app

---

## Future improvements

* Add more features to improve accuracy
* Improve UI design
* Show model accuracy in app
* Deploy online

---

## Author

Amrit Raj
