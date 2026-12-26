import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing. Check your .env file.")

client = Groq(api_key=api_key)

app = FastAPI(title="Rep Crew AI")

class WorkoutRequest(BaseModel):
    level: str = Field(max_length=30)
    duration: int = Field(ge=2, le=10)
    goal: str = Field(max_length=150)
    equipment: str = Field(max_length=30)

@app.get("/")
def home():
    return FileResponse(os.path.join(os.path.dirname(__file__), "index.html"))

@app.post("/api/workout-plan")
def create_workout(data: WorkoutRequest):
    prompt = f"""
    Create a simple beginner-friendly home workout.

    Fitness level: {data.level}
    Available time: {data.duration} minutes
    Goal: {data.goal}
    Equipment: {data.equipment}

    Rules:
    - Make the plan suitable for a beginner.
    - Include a short warm-up and cooldown if time allows.
    - Give clear exercise names, repetitions or duration, and simple instructions.
    - Offer easier alternatives where useful.
    - Keep the tone friendly and encouraging, never judgmental.
    - Do not make medical claims or recommend extreme exercise.
    - Remind the user to stop if they feel pain or unwell.
    - Return a short plan in plain text. No Markdown symbols or tables.
    """

    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are Rep Crew, a supportive fitness companion for beginners."
                },
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            reasoning_effort="low"
        )

        plan = completion.choices[0].message.content
        if not plan:
            raise ValueError("Empty plan")

        return {"plan": plan}

    except Exception as error:
        print("GROQ ERROR:", type(error).__name__, str(error))
        raise HTTPException(status_code=500, detail="The AI planner is unavailable.")
