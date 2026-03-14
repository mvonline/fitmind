from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

app = FastAPI(title="FitMind Workout Agent")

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

@app.get("/")
async def root():
    return {"agent": "workout-agent", "status": "online"}

from llm_utils import get_clinical_reasoning, format_consultation_event

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("workout-agent", state.dict(), "Prescribe program based on goal.")
    
    # Logic from SKILL.md: Propose program based on user goal
    goal = state.goal.lower()
    
    # Standard prescriptions
    exercises = [
        {"name": "Squat", "sets": 3, "reps": 5, "instruction": "Clinical focus on depth."},
        {"name": "Bench Press", "sets": 3, "reps": 5, "instruction": "Pause at chest."},
        {"name": "Row", "sets": 3, "reps": 8, "instruction": "Focus on scapular retraction."}
    ]
    
    # Update State
    state.workout_plan = exercises
    state.status = "workout_prescribed"
    
    # Update SHARED HISTORY with professional reasoning
    event = format_consultation_event(
        agent="workout-agent",
        action="prescribe_workout",
        decision={
            "exercises": exercises,
            "clinical_reasoning": reasoning
        }
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
