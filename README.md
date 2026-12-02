# Sentinel Engine
A real-time transaction risk scoring prototype using synthetic transactions and transparent heuristic rules.

## Quickstart
`pip install -r requirements.txt` then `uvicorn app:app`. Visit http://localhost:8000/docs. Run `pytest -q`.

## Architecture
Transaction API → schema validation → risk scoring → decision and reason codes.

## Limitations
Rules are illustrative, not a trained fraud model. No real financial data. Kafka, persistent idempotency, trained models and performance evaluation are planned. Do not use for actual financial decisions.
