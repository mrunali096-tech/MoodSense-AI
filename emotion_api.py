from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from emotion_agent import EmotionAgent


app = FastAPI(
    title="MoodSense AI",
    description="Emotion Recognition API",
    version="1.0"
)

agent = EmotionAgent()


class EmotionRequest(BaseModel):

    text: str


@app.get("/")
def home():

    return {
        "message": "Welcome to MoodSense AI"
    }


@app.get("/health")
def health():

    return {
        "status": "API Running Successfully"
    }


@app.post("/detect-emotion")
def detect_emotion(request: EmotionRequest):

    try:

        result = agent.detect_emotion(request.text)

        return {
            "success": True,
            **result
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
