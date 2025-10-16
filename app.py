# uvicorn app:app --reload
import joblib
import os
from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI()

# Load model

# BASE_DIR = os.path.dirname(os.path.abspath(file))
# model_path os.path.join(BASE_DIR, "model.pkl")

model =joblib.load("model.pkl") 

# Input schema

class ModelInput(BaseModel):
    age: float
    height: float
    weight: float

#Root route
@app.get("/")
def home():
    return {"message": "API is running! Go to /docs to test prediction."}

# Prediction route
@app.post("/predict")
def predict(input_data: ModelInput):
    features = np.array([[input_data.age, input_data.height, input_data.weight]])
    prediction =model.predict(features)
    return {"prediction": prediction.tolist()}