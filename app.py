from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(title="Sentinel Engine")

class Transaction(BaseModel):
    transaction_id: str = Field(min_length=1, max_length=128)
    amount: float = Field(gt=0, le=1e9, allow_inf_nan=False)
    recent_transactions: int = Field(ge=0, le=100000)
    new_device: bool = False
    country_mismatch: bool = False

class Decision(BaseModel):
    transaction_id: str
    risk_score: int
    decision: Literal["allow", "review"]
    reasons: list[str]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/score", response_model=Decision)
def score(tx: Transaction):
    rules = [
        (tx.amount >= 10000, 30, "high_amount"),
        (tx.recent_transactions >= 5, 35, "high_velocity"),
        (tx.new_device, 20, "new_device"),
        (tx.country_mismatch, 25, "country_mismatch"),
    ]
    risk = min(100, sum(weight for matched, weight, _ in rules if matched))
    return Decision(transaction_id=tx.transaction_id, risk_score=risk,
                    decision="review" if risk >= 50 else "allow",
                    reasons=[reason for matched, _, reason in rules if matched])

from pathlib import Path
from fastapi.responses import FileResponse

@app.get('/dashboard', include_in_schema=False)
def dashboard():
    return FileResponse(Path(__file__).with_name('dashboard.html'))
