"""Optional trained-model API. Load only locally generated trusted artifacts."""
import math
import joblib
from fastapi import FastAPI
from app import Transaction
from pathlib import Path

app = FastAPI(title="Sentinel ML")
model = joblib.load(Path("artifacts/risk-model.joblib"))

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/score")
def score(tx: Transaction):
    features = [[math.log1p(tx.amount), tx.recent_transactions,
                 int(tx.new_device), int(tx.country_mismatch)]]
    probability = float(model.predict_proba(features)[0,1])
    return {"transaction_id":tx.transaction_id,"probability":probability,
            "decision":"review" if probability >= .5 else "allow",
            "model":"synthetic-logistic-v1"}
