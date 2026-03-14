from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Supplement Agent")

class ConsultationEvent(BaseModel):
    agent: str
    action: str
    decision: Any
    timestamp: str = datetime.utcnow().isoformat()

class FitMindState(BaseModel):
    user_id: str
    goal: str = "fit body"
    history: List[ConsultationEvent] = []
    status: str = "init"

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("supplement-agent", state.dict(), "Prescribe stack.")
    
    decision = {
        "recommended_stack": [{"name": "Creatine", "dose": "5g"}],
        "clinical_reasoning": reasoning
    }
    
    state.status = "supplements_prescribed"
    event = format_consultation_event(
        agent="supplement-agent",
        action="prescribe_stack",
        decision=decision
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
