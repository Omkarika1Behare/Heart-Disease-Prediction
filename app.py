import streamlit as st
import joblib
import numpy as np

#Load Trained model
model=joblib.load("forest_model.pkl")

st.title("Heart Disease Prediction System")
st.write("Enter the patient's details below:")
age=st.number_input("Age",20,100,50)
sex=st.selectbox("Sex",["Female","Male"])
cp=st.selectbox("Chest Pain Type (0-3)",[0,1,2,3])
trestbps=st.number_input("Resting Blood Pressure",80,250,120)
chol=st.number_input("Cholesterol",100,600,200)
fbs=st.selectbox("Fasting Blood Sugar > 120 mg/dl",[0,1])
restecg=st.selectbox("Resting ECG",[0,1,2])
thalach=st.number_input("Maximum Heart Rate",60,220,150)
exang=st.selectbox("Exercise Induced Angina",[0,1])
oldpeak=st.number_input("Oldpeak",0.0,7.0,1.0)
slope=st.selectbox("Slope",[0,1,2])
ca=st.selectbox("Number of Major Vessels",[0,1,2,3,4])
thal=st.selectbox("Thal",[0,1,2,3])

#Convert Male/Female to 1/0
sex=1 if sex=="Male" else 0

if st.button("Predict"):
    data=np.array([[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
    prediction=model.predict(data)
    probability=model.predict_proba(data)
    confidence=probability[0][prediction[0]]*100
    if prediction[0]==1:
        st.error("Heart Disease Detected")
    else:
        st.success("No Heart Disease Detected")
    st.info(f"Prediction Confidence: {confidence:.2f}%")