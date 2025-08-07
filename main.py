from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class ScoresRequest(BaseModel):
    scores: List[float]

@app.post("/average-score")
def calculate_average_score(request: ScoresRequest):
    if not request.scores:
        return {"average": 0.0}
    average = sum(request.scores) / len(request.scores)
    return {"average": round(average, 2)}
