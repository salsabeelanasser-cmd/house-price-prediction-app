from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import joblib
from contextlib import asynccontextmanager
from app.schemas import PredictionRequest

model_container = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # تحميل النموذج عند بدء التشغيل
    model_container["model"] = joblib.load("models/house_price.pkl")
    print("Model loaded successfully!")
    yield
    model_container.clear()

app = FastAPI(title="House Price Prediction API", lifespan=lifespan)

# تفعيل CORS للتواصل مع Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/predict")
def predict(request: PredictionRequest):
    input_data = pd.DataFrame([request.model_dump()])
    model = model_container["model"]
    pred_log = model.predict(input_data)
    predicted_price = float(np.expm1(pred_log)[0])
    return {"predicted_price": predicted_price}