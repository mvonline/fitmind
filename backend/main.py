from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="FitMind AI API")

@app.get("/")
async def root():
    return {"message": "Welcome to FitMind AI API", "status": "online"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
