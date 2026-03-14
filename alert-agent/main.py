from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Alert Agent")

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
    status: str = "init"

CRITICAL_TRIGGERS = ["chest pain", "fainting", "severe injury", "suicidal", "eating disorder"]

@app.get("/")
async def root():
    return {"agent": "alert-agent", "status": "online"}

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Safety Reasoning
    # Scan user intent/history for clinical red flags
    reasoning = get_clinical_reasoning("alert-agent", state.dict(), "Perform safety scan.")
    
    # Safety Logic: Simple check
    alerts = []
    if "chest pain" in state.goal.lower():
        alerts.append("CRITICAL: Chest pain detected. Escalate to medical specialist.")
        
    state.status = "safety_cleared" if not alerts else "safety_alert"
    
    # Update SHARED HISTORY
    event = format_consultation_event(
        agent="alert-agent",
        action="safety_scan",
        decision={
            "passed": len(alerts) == 0,
            "alerts": alerts,
            "clinical_red_flag_scan": reasoning
        }
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
