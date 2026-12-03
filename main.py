import os
from fastapi import FastAPI, Depends, Header, HTTPException
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Task 1 - API Key Auth")

API_KEY = os.getenv("API_KEY")

# Reusable Dependency
def verify_api_key(x_api_key: str | None = Header(default=None, alias="X-API-Key")):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="API key missing")
    if x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API key")
    return x_api_key

@app.get("/secure-data")
def secure_data(api_key: str = Depends(verify_api_key)):
    return {"data": "secret"}

@app.get("/secure-data-2")
def secure_data_2(api_key: str = Depends(verify_api_key)):
    return {"data": "secret - second endpoint also protected"}

@app.get("/")
def home():
    return {"message": "API is running, use /secure-data with X-API-Key"}