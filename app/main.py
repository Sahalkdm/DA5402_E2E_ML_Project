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

app = FastAPI(title="Used Car Price Prediction API")

# BASE_DIR = Path(__file__).resolve().parent
# MODEL_PATH = BASE_DIR / "models" / "price_model_RF_v1.pkl"

# model = joblib.load(MODEL_PATH)

# ---------------- MLflow Connection ---------------- #
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")

mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)

# Load Production model from Registry
MODEL_URI = "models:/CarPriceModel/Production"

model = mlflow.pyfunc.load_model(MODEL_URI)


# ---------------- Prometheus Custom Metrics ---------------- #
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

# ---------------- Request Schema ---------------- #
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

# ---------------- Auto API Metrics ---------------- #
Instrumentator().instrument(app).expose(app)

# ---------------- Health Checks ---------------- #
@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/ready")
def ready():
    return {"status": "ready"}

# ---------------- Prediction ---------------- #
@app.post("/predict")
def predict(data: CarInput):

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
        PREDICTION_ERRORS.inc()
        raise HTTPException(status_code=500, detail=str(e))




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
