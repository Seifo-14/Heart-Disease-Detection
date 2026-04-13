import streamlit as st
import joblib
import pandas as pd
import os

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_dir = os.path.join(base_dir, "ml_model")

st.title("Heart Disease Detection System")
st.write("Enter patient records below to predict the risk of heart disease.")

try:
    model = joblib.load(os.path.join(model_dir, "model.pkl"))
    features = joblib.load(os.path.join(model_dir, "model_features.pkl"))
    scaler = joblib.load(os.path.join(model_dir, "scaler.pkl"))
except FileNotFoundError:
    st.error("Model or Scaler not found. Please train the model and generate the scaler first by running utils/data_processing.py and ml_model/train_model.py.")
    st.stop()

st.subheader("Patient Indicators")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=50)
    sex = st.selectbox("Sex", options=[0, 1], format_func=lambda x: "Male" if x == 1 else "Female")
    cp = st.selectbox("Chest Pain Type (cp)", options=[0, 1, 2, 3])
    trestbps = st.number_input("Resting Blood Pressure (mm Hg)", min_value=50, max_value=250, value=120)
    chol = st.number_input("Cholesterol (mg/dl)", min_value=100, max_value=600, value=200)
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", options=[0, 1])

with col2:
    restecg = st.selectbox("Resting ECG Results", options=[0, 1, 2])
    thalach = st.number_input("Maximum Heart Rate Achieved", min_value=60, max_value=220, value=150)
    exang = st.selectbox("Exercise Induced Angina", options=[0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    oldpeak = st.number_input("ST Depression Induced by Exercise (oldpeak)", min_value=0.0, max_value=10.0, value=1.0)
    slope = st.selectbox("Slope of the Peak Exercise ST Segment", options=[0, 1, 2])
    ca = st.selectbox("Number of Major Vessels Colored by Fluoroscopy (ca)", options=[0, 1, 2, 3, 4])
    thal = st.selectbox("Thalassemia (thal)", options=[0, 1, 2, 3])

if st.button("Predict Risk"):
    # 1. Create a raw dataframe with the numerical variables we need to scale
    numerical_cols = ['age', 'trestbps', 'chol', 'thalach', 'oldpeak']
    raw_num_df = pd.DataFrame([[age, trestbps, chol, thalach, oldpeak]], columns=numerical_cols)
    
    # 2. Scale them using the saved scaler
    scaled_num = scaler.transform(raw_num_df)
    
    # 3. Construct the exact required features dictionary for the model
    # Features model expects (based on top 10 selection):
    # ['thal_2', 'thal_3', 'exang', 'oldpeak', 'thalach', 'slope_2', 'slope_1', 'cp_2', 'sex', 'ca_2']
    
    input_dict = {f: 0 for f in features}
    
    # Fill in scaled numerical values if they exist in features
    if 'oldpeak' in features:
        input_dict['oldpeak'] = scaled_num[0][numerical_cols.index('oldpeak')]
    if 'thalach' in features:
        input_dict['thalach'] = scaled_num[0][numerical_cols.index('thalach')]
    if 'age' in features:
        input_dict['age'] = scaled_num[0][numerical_cols.index('age')]
    if 'trestbps' in features:
        input_dict['trestbps'] = scaled_num[0][numerical_cols.index('trestbps')]
    if 'chol' in features:
        input_dict['chol'] = scaled_num[0][numerical_cols.index('chol')]
        
    # Fill in the binary/raw variables
    if 'sex' in features: input_dict['sex'] = sex
    if 'exang' in features: input_dict['exang'] = exang
    if 'fbs' in features: input_dict['fbs'] = fbs
    
    # Fill in the categorical one-hot encoded variables
    if f'thal_{thal}' in features: input_dict[f'thal_{thal}'] = 1
    if f'cp_{cp}' in features: input_dict[f'cp_{cp}'] = 1
    if f'slope_{slope}' in features: input_dict[f'slope_{slope}'] = 1
    if f'ca_{ca}' in features: input_dict[f'ca_{ca}'] = 1
    if f'restecg_{restecg}' in features: input_dict[f'restecg_{restecg}'] = 1
    
    # Create final dataframe
    final_df = pd.DataFrame([input_dict])
    
    # Predict
    prediction = model.predict(final_df)[0]
    
    st.subheader("Prediction Result")
    if prediction == 1:
        st.error("🚨 High Risk of Heart Disease Detected. Please consult a doctor.")
    else:
        st.success("✅ Low Risk of Heart Disease. Stay healthy!")