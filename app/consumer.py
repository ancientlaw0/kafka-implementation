import json
from app.models import insert_trace
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "traces",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

for message in consumer:
    data = message.value

    insert_trace(
        data["model"],
        data["latency"],
        data["prompt"]
    )