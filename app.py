import streamlit as st 
import numpy as np
import joblib
import warnings

warnings.filterwarnings("ignore")

model = joblib.load("best_model.pkl")

st.title("Student Exam Score Prediction")

study_hours = st.slider("Study Hours per day", 0.0, 12.0, 2.0 ) # min, max, base value
attendance = st.slider("Attendance percentage", 0.0, 100.0, 75.0 ) # min, max, base value
mental_health = st.slider("Mental health rating (1-10)",1, 10, 5 ) # min, max, base value
sleep_hours = st.slider("Sleep Hours per Night", 0.0, 12.0, 7.0 ) # min, max, base value
part_time_job = st.selectbox("Part-time job", ["No","Yes"])


# encoded handling:
ptj_encoded = 1 if part_time_job == "Yes" else 0

if st.button("Predict Exam Score") :
    input_data = np.array([[study_hours,attendance,mental_health, sleep_hours,ptj_encoded]])
    
    prediction = model.predict(input_data)[0]
    
    prediction = max(0, min(100,prediction)) # if model predicts less than 0 or above hundred.
    
    st.success(f"predicted Exam Score: {prediction: .2f}")
    