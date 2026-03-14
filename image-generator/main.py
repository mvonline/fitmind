from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime
import os

app = FastAPI(title="FitMind Image Generator")

class ImageRequest(BaseModel):
    exercise_name: str
    body_type: str = "athletic_male"
    equipment: List[str] = []
    primary_muscles: List[str] = []
    secondary_muscles: List[str] = []
    language: str = "en"
    injury_flags: List[str] = []

class ImageFrame(BaseModel):
    frame_type: str # start, mid, end, mistake
    image_url: str
    annotations: List[str]
    prompt: str

@app.get("/")
async def root():
    return {"agent": "image-generator", "status": "online"}

@app.post("/generate")
async def generate_images(req: ImageRequest):
    # Logic derived from SKILL.md
    
    # Constructing the Brand-Compliant Prompts for each frame
    frames = []
    frame_types = ["start", "end"]
    if "squat" in req.exercise_name.lower() or "deadlift" in req.exercise_name.lower():
        frame_types = ["start", "mid", "end"]
        
    for frame in frame_types:
        prompt = f"""
        FitMind AI Professional Anatomical Illustration.
        Exercise: {req.exercise_name}
        Frame: {frame.upper()}
        Body: {req.body_type.replace('_', ' ')}
        Equipment: {', '.join(req.equipment)}
        Primary Highlight (#D85A30): {', '.join(req.primary_muscles)}
        Secondary Highlight (#EF9F27): {', '.join(req.secondary_muscles)}
        Style: Flat medical-grade anatomical illustration, white background #F8F8F8.
        """
        
        # In a real environment, we'd call Stability AI / Midjourney / DALL-E 3
        # For now, we return a high-quality placeholder with the generated prompt
        # and simulated annotations.
        
        frames.append(ImageFrame(
            frame_type=frame,
            image_url=f"https://cdn.fitmind.ai/mock/{req.exercise_name.lower().replace(' ', '_')}_{frame}.webp",
            annotations=[f"Ensure correct {frame} position for {req.exercise_name}."],
            prompt=prompt.strip()
        ))
        
    # LOGGING
    print(f"Generated {len(frames)} frames for {req.exercise_name}")
    
    return {
        "exercise": req.exercise_name,
        "frames": frames,
        "metadata": {
            "cached": False,
            "style": "clean_anatomical"
        }
    }
