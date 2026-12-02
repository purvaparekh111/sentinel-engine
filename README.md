# Sentinel Engine
A real-time transaction risk scoring prototype using synthetic transactions and transparent heuristic rules.

## Quickstart
`pip install -r requirements.txt` then `uvicorn app:app`. Visit http://localhost:8000/docs. Run `pytest -q`.

## Architecture
Transaction API → schema validation → risk scoring → decision and reason codes.

## Limitations
Rules are illustrative, not a trained fraud model. No real financial data. Kafka, persistent idempotency, trained models and performance evaluation are planned. Do not use for actual financial decisions.

## Free local Kafka stack
Run `docker compose up --build`. The worker consumes `transactions` and publishes `decisions`; malformed inputs go to `transactions.invalid`. The default API uses heuristic scoring. Delivery is at least once; consumers must deduplicate transaction IDs.

## Train and serve the synthetic ML baseline
Install `requirements.txt` and `ml/requirements.txt`, then run `python ml/train.py` and `uvicorn ml.serve:app --port 8001`. Training prints measured evaluation metrics on synthetic held-out data. Only load trusted locally generated model artifacts. No paid service is required.

## Interactive demo
Open http://localhost:8000/dashboard after starting the API. The dashboard submits real requests and displays response data and client-observed latency. No external services required.
