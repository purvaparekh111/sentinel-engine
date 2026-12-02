from fastapi.testclient import TestClient
from app import app
client = TestClient(app)
def test_health():
    assert client.get("/health").json() == {"status":"ok"}
def test_low_risk():
    r = client.post("/score", json={"transaction_id":"t1","amount":50,"recent_transactions":1})
    assert r.status_code == 200 and r.json()["decision"] == "allow"
def test_high_risk():
    r = client.post("/score", json={"transaction_id":"t2","amount":20000,"recent_transactions":6,"new_device":True,"country_mismatch":True})
    assert r.status_code == 200 and r.json()["risk_score"] == 100 and r.json()["decision"] == "review"
    assert len(r.json()["reasons"]) == 4
def test_invalid_amount():
    assert client.post("/score", json={"transaction_id":"t3","amount":-1,"recent_transactions":0}).status_code == 422
