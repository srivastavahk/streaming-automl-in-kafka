#!/bin/bash
docker-compose -f kafka_cluster/docker-compose.yml up -d
python3 kafka_cluster/producer.py &
python3 kafka_cluster/consumer.py &
streamlit run dashboard/app.py
