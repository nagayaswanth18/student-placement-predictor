import joblib
import pandas as pd
import streamlit as st

model = joblib.load("models/placement_model.joblib")

st.title("Campus Placement Predictor")
st.write("Enter student academic scores and background details to predict placement status.")

gender = st.selectbox("Gender", ["M", "F"])
ssc_p = st.number_input("10th Percentage (ssc_p)", min_value=0.0, max_value=100.0, value=67.0)
ssc_b = st.selectbox("10th Board (ssc_b)", ["Central", "Others"])
hsc_p = st.number_input("12th Percentage (hsc_p)", min_value=0.0, max_value=100.0, value=65.0)
hsc_b = st.selectbox("12th Board (hsc_b)", ["Central", "Others"])
hsc_s = st.selectbox("12th Stream (hsc_s)", ["Commerce", "Science", "Arts"])
degree_p = st.number_input("Degree Percentage (degree_p)", min_value=0.0, max_value=100.0, value=66.0)
degree_t = st.selectbox("Degree Type (degree_t)", ["Comm&Mgmt", "Sci&Tech", "Others"])
workex = st.selectbox("Work Experience (workex)", ["No", "Yes"])
etest_p = st.number_input("Employability Test Percentage (etest_p)", min_value=0.0, max_value=100.0, value=70.0)
specialisation = st.selectbox("MBA Specialisation", ["Mkt&Fin", "Mkt&HR"])
mba_p = st.number_input("MBA Percentage (mba_p)", min_value=0.0, max_value=100.0, value=62.0)

if st.button("Predict Placement"):
    input_data = pd.DataFrame(
        [
            {
                "gender": gender,
                "ssc_p": ssc_p,
                "ssc_b": ssc_b,
                "hsc_p": hsc_p,
                "hsc_b": hsc_b,
                "hsc_s": hsc_s,
                "degree_p": degree_p,
                "degree_t": degree_t,
                "workex": workex,
                "etest_p": etest_p,
                "specialisation": specialisation,
                "mba_p": mba_p,
            }
        ]
    )

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    if prediction == 1:
        st.success(f"Placed! (Placement Probability: {probability:.1%})")
    else:
        st.error(f"Not Placed (Placement Probability: {probability:.1%})")