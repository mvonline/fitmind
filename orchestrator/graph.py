import os
import requests
from typing import TypedDict, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from datetime import datetime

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

# Define the State
class AgentState(TypedDict):
    user_id: str
    goal: str
    history: List[Dict[str, Any]]
    workout_plan: Optional[List[Dict]]
    nutrition_plan: Optional[Dict]
    health_metrics: Optional[Dict]
    vision_analysis: Optional[Dict]
    status: str
    booklet_info: Optional[Any]

# Node Functions
def call_agent(state: AgentState, name: str, url: str) -> AgentState:
    print(f"Graph Node: Consulting {name} Agent...")
    try:
        res = requests.post(f"{url}/consult", json=state)
        if res.status_code == 200:
            new_state = res.json()
            # Merge logic: updates the state with the agent's response
            return {**state, **new_state}
        else:
            print(f"Error consulting {name}: {res.text}")
            return state
    except Exception as e:
        print(f"Exception in node {name}: {e}")
        return state

def alert_node(state: AgentState): return call_agent(state, "Alert", ALERT_URL)
def health_node(state: AgentState): return call_agent(state, "Health", HEALTH_URL)
def workout_node(state: AgentState): return call_agent(state, "Workout", WORKOUT_URL)
def nutrition_node(state: AgentState): return call_agent(state, "Nutrition", NUTRITION_URL)
def sleep_node(state: AgentState): return call_agent(state, "Sleep", SLEEP_URL)
def medical_node(state: AgentState): return call_agent(state, "Medical", MEDICAL_URL)
def supplement_node(state: AgentState): return call_agent(state, "Supplement", SUPPLEMENT_URL)
def vision_node(state: AgentState): return call_agent(state, "Vision", VISION_URL)
def psychology_node(state: AgentState): return call_agent(state, "Psychology", PSYCHOLOGY_URL)
def progress_node(state: AgentState): return call_agent(state, "Progress", PROGRESS_URL)

def booklet_node(state: AgentState):
    print("Graph Node: Compiling Booklet...")
    try:
        res = requests.post(f"{BOOKLET_URL}/generate", json=state)
        state["booklet_info"] = res.json() if res.status_code == 200 else "Failed"
    except:
        state["booklet_info"] = "Exception"
    return state

# Define the Graph
workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("alert", alert_node)
workflow.add_node("health_sync", health_node)
workflow.add_node("workout", workout_node)
workflow.add_node("nutrition", nutrition_node)
workflow.add_node("sleep", sleep_node)
workflow.add_node("medical", medical_node)
workflow.add_node("supplement", supplement_node)
workflow.add_node("vision", vision_node)
workflow.add_node("psychology", psychology_node)
workflow.add_node("progress", progress_node)
workflow.add_node("booklet", booklet_node)

# Define the Edges (Linear for now, but easily branchable)
workflow.set_entry_point("alert")
workflow.add_edge("alert", "health_sync")
workflow.add_edge("health_sync", "workout")
workflow.add_edge("workout", "nutrition")
workflow.add_edge("nutrition", "sleep")
workflow.add_edge("sleep", "medical")
workflow.add_edge("medical", "supplement")
workflow.add_edge("supplement", "vision")
workflow.add_edge("vision", "psychology")
workflow.add_edge("psychology", "progress")
workflow.add_edge("progress", "booklet")
workflow.add_edge("booklet", END)

# Compile the Graph
graph = workflow.compile()
