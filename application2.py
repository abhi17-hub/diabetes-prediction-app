import streamlit as st
import pickle

# Load model
with open("linear_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Diabetes Prediction App")

st.write("Enter values:")

feature_names = ["age","sex","bmi","bp","s1","s2","s3","s4","s5","s6"]

inputs = []

for name in feature_names:
    val = st.number_input(name)
    inputs.append(val)

if st.button("Predict"):
    prediction = model.predict([inputs])
    st.success(f"Prediction: {prediction[0]}")