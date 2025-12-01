from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost:5173",  # Vite default port
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Score(BaseModel):
    name: str
    score: int

# In-memory storage for scores
high_scores: List[Score] = []

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Block Breaker API is running"}

@app.get("/scores", response_model=List[Score])
def get_scores():
    # Return top 10 scores
    return sorted(high_scores, key=lambda x: x.score, reverse=True)[:10]

@app.post("/scores", response_model=Score)
def add_score(score: Score):
    high_scores.append(score)
    return score
