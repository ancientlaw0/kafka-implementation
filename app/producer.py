import json
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

def publish_trace(model, latency, prompt):
    producer.send(
        "traces",
        {
            "model": model,
            "latency": latency,
            "prompt": prompt
        }
    )

    producer.flush()