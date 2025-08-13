from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import re

app = FastAPI()

# Load the scraped fields from fields.json
with open("../scraper/fields.json", "r") as f:
    scraped_fields = json.load(f)

# Model for incoming data
class FormData(BaseModel):
    aadhaar: str
    pan: str

# Root endpoint
@app.get("/")
def home():
    return {"message": "Backend is running"}

# Validation functions
def validate_aadhaar(aadhaar: str) -> bool:
    # Aadhaar should be exactly 12 digits
    return bool(re.fullmatch(r"\d{12}", aadhaar))

def validate_pan(pan: str) -> bool:
    # PAN format: 5 uppercase letters, 4 digits, 1 uppercase letter
    return bool(re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]{1}", pan))

# Submit endpoint
@app.post("/submit")
def submit_form(data: FormData):
    if not validate_aadhaar(data.aadhaar):
        raise HTTPException(status_code=400, detail="Invalid Aadhaar number")
    if not validate_pan(data.pan):
        raise HTTPException(status_code=400, detail="Invalid PAN number")
    
    return {"message": "Form submitted successfully", "data": data.dict()}

# Endpoint to get scraped form fields
@app.get("/fields")
def get_fields():
    return scraped_fields
