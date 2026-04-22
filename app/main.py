from fastapi import FastAPI
from pydantic import BaseModel
import random

app = FastAPI()

class ProductInput(BaseModel):
    title: str
    description: str
    category: str
    location: str

@app.get("/")
def home():
    return {"message": "Smart Price Estimator API Running"}

@app.post("/predict")
def predict(data: ProductInput):
    price = random.randint(10000, 50000)
    return {
        "suggested_price": price,
        "range": f"{price-2000} - {price+2000}"
    }