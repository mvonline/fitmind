import requests
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="FitMind Orchestrator (Full Collaborative Chain)")

# Enable CORS for the Futuristic Clinical Dashboard
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict to frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Service URLs
ALERT_URL = os.getenv("ALERT_AGENT_URL", "http://alert-agent:8003")
HEALTH_URL = os.getenv("HEALTH_INTEGRATION_URL", "http://health-integration:8013")
WORKOUT_URL = os.getenv("WORKOUT_AGENT_URL", "http://workout-agent:8001")
NUTRITION_URL = os.getenv("NUTRITION_AGENT_URL", "http://nutrition-agent:8002")
SLEEP_URL = os.getenv("SLEEP_AGENT_URL", "http://sleep-agent:8005")
PSYCHOLOGY_URL = os.getenv("PSYCHOLOGY_AGENT_URL", "http://psychology-agent:8006")
SUPPLEMENT_URL = os.getenv("SUPPLEMENT_AGENT_URL", "http://supplement-agent:8007")
MEDICAL_URL = os.getenv("MEDICAL_AGENT_URL", "http://medical-agent:8010")
VISION_URL = os.getenv("VISION_AGENT_URL", "http://vision-agent:8012")
PROGRESS_URL = os.getenv("PROGRESS_AGENT_URL", "http://progress-agent:8011")
BOOKLET_URL = os.getenv("BOOKLET_GENERATOR_URL", "http://booklet-generator:8008")

class PlanRequest(BaseModel):
    user_id: str
    goal: str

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

from graph import graph

@app.post("/generate-full-plan")
async def generate_plan(req: PlanRequest):
    # Prepare initial state
    initial_state = {
        "user_id": req.user_id,
        "goal": req.goal,
        "history": [],
        "workout_plan": None,
        "nutrition_plan": None,
        "health_metrics": None,
        "vision_analysis": None,
        "status": "init",
        "booklet_info": None
    }
    
    try:
        # Invoke the LangGraph StateGraph
        print(f"Orchestrator: Invoking Clinical Graph for User {req.user_id}...")
        final_state = await graph.ainvoke(initial_state)
        
        return {
            "summary": "Transformation plan generation complete.",
            "state": final_state,
            "booklet_info": final_state.get("booklet_info", "Booklet gen failed")
        }
        
    except Exception as e:
        print(f"Graph Invocation Failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
