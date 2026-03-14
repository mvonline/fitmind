from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Psychology Agent")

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
    reasoning = get_clinical_reasoning("psychology-agent", state.dict(), "Prescribe habit formation strategy.")
    
    decision = {
        "psychological_strategy": "Implementation Intentions",
        "micro_habit": "1 minute mindfulness",
        "clinical_reasoning": reasoning
    }
    
    state.status = "psychology_guided"
    event = format_consultation_event(
        agent="psychology-agent",
        action="prescribe_habit",
        decision=decision
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
