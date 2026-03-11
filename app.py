import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl","rb"))

st.title("Heart Risk Prediction")

age = st.number_input("Enter Age")

hypertension = st.selectbox("Hypertension", [0,1])

heart_disease = st.selectbox("Heart Disease", [0,1])

glucose = st.number_input("Average Glucose Level")

bmi = st.number_input("BMI")

if st.button("Predict"):

    input_data = np.array([[age,hypertension,heart_disease,glucose,bmi]])

    prediction = model.predict(input_data)

    if prediction == 1:
        st.error("High Risk of Stroke")
    else:
        st.success("Low Risk")