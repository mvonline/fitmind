from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Progress Agent")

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
    reasoning = get_clinical_reasoning("progress-agent", state.dict(), "Analyze projected success.")
    
    decision = {
        "estimated_completion_weeks": 12,
        "success_probability": 0.85,
        "clinical_reasoning": reasoning
    }
    
    state.status = "progress_analyzed"
    event = format_consultation_event(
        agent="progress-agent",
        action="project_success",
        decision=decision
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
