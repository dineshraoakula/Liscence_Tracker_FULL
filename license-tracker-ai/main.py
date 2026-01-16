from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="License Tracker AI")

class LicenseData(BaseModel):
    software_name: str
    current_version: str
    latest_version: str
    expiry_date: str   # yyyy-mm-dd
    vendor: str

@app.post("/predict-risk")
def predict_risk(data: LicenseData):
    today = datetime.today().date()
    expiry = datetime.strptime(data.expiry_date, "%Y-%m-%d").date()
    days_left = (expiry - today).days

    risk = "LOW"
    if days_left < 30:
        risk = "HIGH"
    elif days_left < 90:
        risk = "MEDIUM"

    if data.current_version != data.latest_version:
        risk = "HIGH"

    return {
        "software": data.software_name,
        "days_left": days_left,
        "risk": risk,
        "message": f"{data.software_name} has {days_left} days left. Risk level: {risk}"
    }
