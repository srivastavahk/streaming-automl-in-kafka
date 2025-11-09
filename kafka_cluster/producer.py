from kafka import KafkaProducer
import pandas as pd, json, time

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092', 'localhost:9093'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

DATASET = 'datasets/electricity.csv'
topic = 'stream_data'

df = pd.read_csv(DATASET)
for _, row in df.iterrows():
    record = row.to_dict()
    producer.send(topic, record)
    time.sleep(0.2)
