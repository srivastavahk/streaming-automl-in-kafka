from kafka import KafkaConsumer
import json
from capymoa_automl.streaming_automl import StreamingAutoML

consumer = KafkaConsumer(
    'stream_data',
    bootstrap_servers=['localhost:9092', 'localhost:9093'],
    auto_offset_reset='earliest',
    enable_auto_commit=True,
    group_id='automl_group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

automl = StreamingAutoML(dataset_name="electricity")

for message in consumer:
    automl.process_instance(message.value)
