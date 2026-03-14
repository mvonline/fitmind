import redis
import json
import os

REDIS_URL = os.getenv("REDIS_URL", "redis://cache:6379/0")
r = redis.from_url(REDIS_URL)

def save_client_state(user_id: str, state: dict):
    """Saves the shared memory state for a client."""
    r.set(f"fitmind:state:{user_id}", json.dumps(state))

def get_client_state(user_id: str) -> dict:
    """Retrieves the shared memory state for a client."""
    data = r.get(f"fitmind:state:{user_id}")
    if data:
        return json.loads(data)
    return None

def update_client_history(user_id: str, event: dict):
    """Appends a new event to the client's consultation history."""
    state = get_client_state(user_id) or {"history": []}
    state["history"].append(event)
    save_client_state(user_id, state)
