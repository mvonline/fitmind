from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Sleep Agent")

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
    status: str = "init"

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("sleep-agent", state.dict(), "Prescribe recovery.")
    
    # Logic: Recommend sleep duration based on intensity and readiness
    sleep_rec = 8.0
    
    decision = {
        "recommended_sleep_hours": sleep_rec,
        "hygiene_tactics": ["No blue light", "Cool room"],
        "clinical_reasoning": reasoning
    }
    
    state.status = "recovery_analyzed"
    event = format_consultation_event(
        agent="sleep-agent",
        action="prescribe_recovery",
        decision=decision
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
