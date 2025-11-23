from fastapi import FastAPI
import joblib
import pandas as pd
from pydantic import BaseModel
import utils.transport
import utils.session
app = FastAPI()

model = joblib.load("models/best_model.pkl")

@app.get("/")
def home():
    return {"message": "Churn prediction API is running!"}



app = FastAPI()

model = joblib.load("models/best_model.pkl")

class ChurnInput(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

@app.post("/predict")
def predict(input_data: ChurnInput):
    df = pd.DataFrame([input_data.dict()])
    prediction = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]
    return {
        "churn": int(prediction),
        "probability": float(prob)
    }

