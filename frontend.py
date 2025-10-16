# streamlit run frontend.py
import streamlit as st
import requests

st.title("ML Prediction App")
st.write("Enter the details to get the model prediction:")

#Input fields
age =st.number_input("Age (cm)", min_value=0.0, max_value=300.0, value=170.0)

height = st.number_input("Height (kg)", min_value=0.0, max_value=500.0, value=70.0)

weight= st.number_input("Weight", min_value=0.0, max_value=200.0, value=120.0)

# Predict button
if st.button("Predict"):
    # Send POST request to FastAPI endpoint
    try:
        response= requests.post(
        "http://127.0.0.1:8000/predict",
        json={"age": age, "height": height, "weight": weight}
        )
# Display prediction
        if response.status_code == 200:
            prediction = response.json().get("prediction")
            st.success(f"Prediction: {prediction}")
        else:
            st.error(f"Error: {response.text}")
    except Exception as e:
        st.error(f"Cannot connect to API: {e}")
