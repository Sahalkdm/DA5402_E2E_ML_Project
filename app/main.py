from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import joblib
import time
from pathlib import Path
import mlflow.pyfunc
import os
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter, Histogram
from utils import load_config
import logging

app = FastAPI(title="Used Car Price Prediction API")

CONFIG = load_config()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# MLflow Connection
MLFLOW_TRACKING_URI = CONFIG["mlflow"]["uri"]

mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)

# Load Production model from Registry
MODEL_URI = CONFIG["mlflow"]["model_uri"]

model = None

@app.on_event("startup")
def load_model_on_startup():
    global model
    MODEL_URI = CONFIG["mlflow"]["model_uri"]
    try:
        logger.info(f"Attempting to load model from: {MODEL_URI}")
        model = mlflow.pyfunc.load_model(MODEL_URI)
        logger.info("Model loaded successfully!")
    except Exception as e:
        logger.error(f"Model load failed: {e}")
        logger.warning("System starting WITHOUT model. Predictions will return 503.")


# Prometheus Custom Metrics
PREDICTION_COUNT = Counter(
    "prediction_requests_total",
    "Total prediction requests"
)

PREDICTION_ERRORS = Counter(
    "prediction_errors_total",
    "Total failed predictions"
)

PREDICTION_LATENCY = Histogram(
    "prediction_latency_seconds",
    "Prediction latency in seconds"
)

# Request Schema
class CarInput(BaseModel):
    company: str
    model_name: str
    year: int
    kms_driven: int
    fuel_type: str
    registration_city: str
    transmission: str
    condition: str
    seller_location: str

# Auto API Metrics
Instrumentator().instrument(app).expose(app)

#  Health Checks
@app.get("/health")
def health():
    return {"status": "healthy"}

# Prediction
@app.post("/predict")
def predict(data: CarInput):
    logger.info("Prediction request received")
    global model
    MODEL_URI = CONFIG["mlflow"]["model_uri"]
    try:
        logger.info(f"Attempting to load model from: {MODEL_URI}")
        model = mlflow.pyfunc.load_model(MODEL_URI)
        logger.info("Model loaded successfully!")
    except Exception as e:
        logger.error(f"Model load failed: {e}")
        logger.warning("System starting WITHOUT model. Predictions will return 503.")


    if model is None:
        raise HTTPException(
            status_code=503, 
            detail="Model is not available yet. Please run the training pipeline."
        )

    start = time.time()

    try:
        df = pd.DataFrame([{
                "Make": data.company,
                "Model": data.model_name,
                "Year": data.year,
                "KM's driven": data.kms_driven,
                "Fuel": data.fuel_type,
                "Registration city": data.registration_city,
                "Transmission": data.transmission,
                "Condition": data.condition,
                "Seller Location": data.seller_location
            }])

        pred = model.predict(df)[0]

        PREDICTION_COUNT.inc()
        PREDICTION_LATENCY.observe(time.time() - start)

        return {
            "predicted_price": round(pred),
            "range": f"{round(pred*0.95)} - {round(pred*1.05)} PKR"
        }

    except Exception as e:
        logger.error("Prediction failed")
        PREDICTION_ERRORS.inc()
        raise HTTPException(status_code=500, detail=str("Error Predicting Price"))




# from fastapi import FastAPI
# from pydantic import BaseModel
# import pandas as pd
# import joblib

# app = FastAPI()

# model = joblib.load("models/price_model_RF_v1.pkl")


# class CarInput(BaseModel):
#     company: str
#     model_name: str
#     year: int
#     kms_driven: int
#     fuel_type: str
#     registration_city: str
#     transmission: str
#     condition: str
#     seller_location: str


# @app.get("/")
# def home():
#     return {"message": "Used Car Price Prediction API Running"}


# @app.post("/predict")
# def predict(data: CarInput):

#     df = pd.DataFrame([{
#         "company": data.company,
#         "model": data.model_name,
#         "year": data.year,
#         "kms_driven": data.kms_driven,
#         "fuel_type": data.fuel_type,
#         "registration_city": data.registration_city,
#         "transmission": data.transmission,
#         "condition": data.condition,
#         "seller_location": data.seller_location
#     }])

#     pred = model.predict(df)[0]

#     return {
#         "predicted_price": round(pred),
#         "range": f"{round(pred*0.95)} - {round(pred*1.05)} PKR"
#     }
