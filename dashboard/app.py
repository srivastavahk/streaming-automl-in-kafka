import streamlit as st
import pandas as pd
import time
import json

st.set_page_config(page_title="Streaming AutoML Dashboard", layout="wide")

st.title("📊 Real-Time Streaming AutoML Monitor")

placeholder = st.empty()

while True:
    try:
        with open("dashboard/stream_data.json") as f:
            data = json.load(f)
        df = pd.DataFrame(data)
        col1, col2, col3 = st.columns(3)
        col1.metric("Latest Accuracy", f"{df['accuracy'].mean():.2f}")
        col2.metric("Total Drifts", df['drift'].sum())
        col3.metric("Current Model", df['model'].iloc[-1])
        st.line_chart(df['accuracy'])
        st.line_chart(df['drift'])
        time.sleep(2)
    except Exception:
        st.warning("Waiting for stream updates...")
        time.sleep(2)
