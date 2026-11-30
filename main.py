import streamlit as st
import joblib as jb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
import joblib as jb

model1 = jb.load("concrete_prediction_model1")
model2 = jb.load("concrete_prediction_model2")

st.title("Concrete Strength Predictor")

with st.form("registration_form", clear_on_submit=False):
    cement = st.number_input("Cement", min_value=0.0, value=0.0)
    bfs = st.number_input("Blast Furnace Slag", min_value=0.0, value=0.0)
    fa = st.number_input("Fly Ash", min_value=0.0, value=0.0)
    water = st.number_input("Water", min_value=0.0, value=0.0)
    sp = st.number_input("Superplasticizer", min_value=0.0, value=0.0)
    ca = st.number_input("Coarse Aggregate", min_value=0.0, value=0.0)
    fa = st.number_input("Fine Aggregate", min_value=0.0, value=0.0)
    age = st.number_input("Age", min_value=0.0, value=0.0)

    submitted = st.form_submit_button("Submit Registration")

if submitted:
    prediction1 = model1.predict([[cement, bfs, fa, water, sp, ca, fa, age]])
    prediction2 = model1.predict([[cement, bfs, fa, water, sp, ca, fa, age]])
    st.subheader(f"Predicted Concrete Compressive Strength of Linear Regression Model: {prediction1[0]:.2f} MPa")
    st.subheader(f"Predicted Concrete Compressive Strength of Random Forest Regressor Model: {prediction2[0]:.2f} MPa")
