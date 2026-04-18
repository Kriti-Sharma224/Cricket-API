from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class MatchInput(BaseModel):
    current_score: int
    wickets: int
    overs_completed: float
    target: int

class Result(BaseModel):
    runs_needed: int
    balls_remaining: int
    required_run_rate: float
    prediction: str

@app.post("/predict/win", response_model=Result)
def predict(match: MatchInput):

    runs_needed = match.target - match.current_score

    total_balls = 120
    balls = int(match.overs_completed * 6)
    balls_remaining = total_balls - balls

    if balls_remaining > 0:
        required_run_rate = (runs_needed / balls_remaining) * 6
    else:
        required_run_rate = 0

    if required_run_rate <= 6:
        prediction = "High Chance"
    elif required_run_rate <= 9:
        prediction = "Medium Chance"
    else:
        prediction = "Low Chance"

    return {
        "runs_needed": runs_needed,
        "balls_remaining": balls_remaining,
        "required_run_rate": round(required_run_rate, 2),
        "prediction": prediction
    }