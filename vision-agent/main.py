from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime
from llm_utils import get_clinical_reasoning, format_consultation_event

app = FastAPI(title="FitMind Vision AI Agent")

class VisionAnalysis(BaseModel):
    exercise_detected: str
    form_score: float
    critical_errors: List[str]
    joint_angles: Dict[str, float]
    recommendation: Optional[str] = None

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
    # Professional Clinical Reasoning
    reasoning = get_clinical_reasoning("vision-agent", state.dict(), "Analyze hypothetical form based on goal.")
    
    analysis = {
        "exercise_detected": "Barbell Back Squat",
        "form_score": 0.82,
        "critical_errors": ["Excessive forward lean"],
        "joint_angles": {"knee": 98.5}
    }
    
    state.vision_analysis = analysis
    state.status = "vision_analyzed"
    
    # Update shared history
    event = format_consultation_event(
        agent="vision-agent",
        action="biomechanical_analysis",
        decision={
            "analysis": analysis,
            "clinical_reasoning": reasoning
        }
    )
    state.history.append(ConsultationEvent(**event))
    return state

@app.get("/")
async def root():
    return {"agent": "vision-agent", "status": "online"}

@app.post("/analyze-form")
async def analyze_form(file: UploadFile = File(...)):
    # Professional Clinical Reasoning (Simulated)
    # real: state = get_state()
    reasoning = get_clinical_reasoning("vision-agent", {}, f"Analyze frame: {file.filename}")
    
    analysis = VisionAnalysis(
        exercise_detected="Barbell Back Squat",
        form_score=0.82,
        critical_errors=["Excessive forward lean"],
        joint_angles={"knee": 98.5},
        recommendation=reasoning
    )
    
    return {
        "status": "analysis_complete",
        "result": analysis,
        "clinical_reasoning": reasoning
    }
