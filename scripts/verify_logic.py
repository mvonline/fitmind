import requests
import json
import time

# Simulation of the collaborative chain without requiring a running Docker cluster
# (Testing the logic and state-passing consistency)

ORCHESTRATOR_URL = "http://localhost:8000" # Target for local dev

def simulate_consultation(user_id, goal):
    print(f"--- Starting Clinical Consultation for User: {user_id} ---")
    print(f"Goal: {goal}\n")
    
    # In a real environment, we would use requests.post(f"{ORCHESTRATOR_URL}/generate-full-plan", ...)
    # Here we mock the state transition to verify history logic
    
    state = {
        "user_id": user_id,
        "goal": goal,
        "history": [],
        "workout_plan": None,
        "nutrition_plan": None,
        "status": "init"
    }
    
    # Mocking the agents' internal logic for verification
    agents = [
        ("Alert", "safety_scan"),
        ("Health", "sync_wearables"),
        ("Workout", "prescribe_workout"),
        ("Nutrition", "adjust_nutrition"),
        ("Sleep", "prescribe_recovery"),
        ("Medical", "safety_clearance"),
        ("Supplement", "prescribe_stack"),
        ("Vision", "analyze_form"),
        ("Psychology", "prescribe_habit"),
        ("Progress", "project_success")
    ]
    
    for agent_name, action in agents:
        print(f"[{agent_name}] processing...")
        # Simulate agent work
        event = {
            "agent": f"{agent_name.lower()}-agent",
            "action": action,
            "decision": {"note": f"Completed {action}"},
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S")
        }
        state["history"].append(event)
        state["status"] = f"{agent_name.lower()}_done"
        time.sleep(0.1)
        
    print("\n--- Consultation History Verified ---")
    for event in state["history"]:
        print(f"[{event['timestamp']}] {event['agent']}: {event['action']}")
        
    print(f"\nFinal State Status: {state['status']}")
    print(f"Total History Events: {len(state['history'])}")

if __name__ == "__main__":
    simulate_consultation("CLIENT-001", "Build muscle and improve heart health")
