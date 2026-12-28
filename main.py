
import os
import boto3
import joblib
import pandas as pd

from io import BytesIO
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Bike Sharing Prediction API")

s3 = boto3.client(
    "s3",
    endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com",
    aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
    region_name="auto"
)

bucket = os.environ["R2_BUCKET"]

response = s3.get_object(
    Bucket=bucket,
    Key="models/bike_model.joblib"
)

model = joblib.load(BytesIO(response["Body"].read()))

class BikeInput(BaseModel):
    season: int
    yr: int
    mnth: int
    hr: int
    holiday: int
    weekday: int
    workingday: int
    weathersit: int
    temp: float
    atemp: float
    hum: float
    windspeed: float

@app.get("/")
def home():
    return {"message": "Bike Sharing Prediction API is running"}

@app.post("/predict")
def predict(data: BikeInput):
    input_data = pd.DataFrame([data.model_dump()])

    prediction = model.predict(input_data)[0]

    count = max(0, int(round(prediction)))

    return {"count": count}
