"""At-least-once Kafka scoring; downstream must deduplicate transaction IDs."""
import json
import os
import httpx
from kafka import KafkaConsumer, KafkaProducer

def main():
    broker = os.getenv("KAFKA_BOOTSTRAP","localhost:9092")
    consumer = KafkaConsumer("transactions", bootstrap_servers=broker,
        group_id="sentinel-v1", enable_auto_commit=False, auto_offset_reset="earliest")
    producer = KafkaProducer(bootstrap_servers=broker, acks="all",
        value_serializer=lambda v:json.dumps(v).encode())
    try:
        with httpx.Client(timeout=10) as client:
            for message in consumer:
                try:
                    tx = json.loads(message.value)
                except (ValueError, UnicodeError):
                    producer.send("transactions.invalid", {"offset":message.offset,"partition":message.partition}).get(timeout=10)
                    consumer.commit()
                    continue
                response = client.post(os.getenv("SCORE_URL","http://localhost:8000/score"),json=tx)
                if response.status_code == 422:
                    producer.send("transactions.invalid",{"offset":message.offset,"partition":message.partition}).get(timeout=10)
                else:
                    response.raise_for_status()
                    result = response.json()
                    producer.send("decisions",key=str(result["transaction_id"]).encode(),value=result).get(timeout=10)
                consumer.commit()
    finally:
        consumer.close()
        producer.close()

if __name__ == "__main__":
    main()
