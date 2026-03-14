from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

app = FastAPI(title="FitMind HealthKit Integration")

class HealthData(BaseModel):
    user_id: str
    resting_heart_rate: float
    hrv: float
    sleep_duration_hrs: float
    timestamp: str = datetime.utcnow().isoformat()

class ConsultationEvent(BaseModel):
    agent: str
    action: str
    decision: Any
    timestamp: str = datetime.utcnow().isoformat()

class FitMindState(BaseModel):
    user_id: str
    goal: str = "fit body"
    history: List[ConsultationEvent] = []
    workout_plan: Optional[List[Dict]] = None
    nutrition_plan: Optional[Dict] = None
    health_metrics: Optional[Dict] = None
    vision_analysis: Optional[Dict] = None
    status: str = "init"

@app.post("/consult")
async def consult(state: FitMindState):
    # Logic: Integrate wearable metrics into state
    state.health_metrics = {
        "resting_heart_rate": 62,
        "hrv": 55.4,
        "readiness": 88.0
    }
    state.status = "health_synced"
    
    # Update shared history
    event = {
        "agent": "health-integration",
        "action": "sync_wearables",
        "decision": state.health_metrics,
        "timestamp": datetime.utcnow().isoformat()
    }
    state.history.append(ConsultationEvent(**event))
    return state

@app.get("/")
async def root():
    return {"agent": "health-integration", "status": "online"}

@app.post("/sync")
async def sync_health_data(data: HealthData):
    # Logic: Validate and persist wearable data
    # In production, this would bridge Apple HealthKit / Garmin / Whoop via API
    
    print(f"Syncing HealthKit data for user {data.user_id}: RHR={data.resting_heart_rate}")
    
    # Calculate Readiness Score based on HRV and Sleep
    readiness = (data.hrv * 0.6) + (data.sleep_duration_hrs * 10 * 0.4)
    readiness = min(100, max(0, readiness))
    
    return {
        "status": "synchronized",
        "readiness_score": round(readiness, 1),
        "alerts": ["Low HRV detected: Recommend reduced training volume."] if data.hrv < 40 else []
    }
