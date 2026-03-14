from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Medical Agent")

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

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("medical-agent", state.dict(), "Perform medical review.")
    
    decision = {
        "clearance_status": "conditional_pass",
        "contraindications": [],
        "clinical_reasoning": reasoning
    }
    
    state.status = "medical_reviewed"
    event = format_consultation_event(
        agent="medical-agent",
        action="safety_clearance",
        decision=decision
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
