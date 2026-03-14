from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Nutrition Agent")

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
    return {"agent": "nutrition-agent", "status": "online"}

@app.post("/consult")
async def consult(state: FitMindState):
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("nutrition-agent", state.dict(), "Prescribe diet.")
    
    # Nutrition Prescription Logic
    calories = 2500
    protein = 180
    
    state.nutrition_plan = {
        "calories": calories,
        "protein_g": protein,
        "carbs_g": 300,
        "fat_g": 70,
        "context_note": reasoning
    }
    state.status = "nutrition_prescribed"
    
    # Update SHARED HISTORY
    event = format_consultation_event(
        agent="nutrition-agent",
        action="adjust_nutrition",
        decision={
            "plan": state.nutrition_plan,
            "clinical_reasoning": reasoning
        }
    )
    state.history.append(ConsultationEvent(**event))
    
    return state
