from fastapi import FastAPI
import pickle
import numpy as np
import os

# Initialize FastAPI app
app = FastAPI()

# Load model
model_path = os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl")
model = pickle.load(open(model_path, "rb"))

# Home route
@app.get("/")
def home():
    return {"message": "Travel Price Prediction API is running!"}

# Prediction route
@app.post("/predict")
def predict(data: dict):
    try:
        features = np.array([[
            data['distance'],
            data['agency'],
            data['gender'],
            data['age'],
            data['travel_month'],
            data['day_of_week'],
            data['route']
        ]])

        prediction = model.predict(features)[0]

        return {"predicted_price": float(prediction)}

    except Exception as e:
        return {"error": str(e)}