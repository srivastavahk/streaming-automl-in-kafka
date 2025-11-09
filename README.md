# Streaming AutoML Framework (CapyMOA + Kafka + Streamlit)

## 📖 Overview
This repository implements an **automated model selection and optimization framework** for streaming machine learning using:
- **CapyMOA’s AutoML module**
- **Apache Kafka (2-node cluster)**
- **Streamlit Dashboard** for live visualization

It performs **real-time adaptive learning** under data drift, dynamically reselecting the best model and tuning hyperparameters.

---

## 🎯 Objectives
- Integrate Kafka for real-time data streaming.
- Use CapyMOA’s `AutoMLClassifier`/`AutoMLRegressor` for online benchmarking.
- Apply drift detectors (ADWIN, DDM, Page Hinkley, HDDMA, HDDMW).
- Auto-select the best model + detector combo under streaming conditions.
- Visualize performance transitions in a Streamlit dashboard.

---

## 🏗️ Architecture
```
Kafka Producer → Kafka Topic → CapyMOA Consumer
↓
AutoML Engine (Model + Drift Detection + Tuning)
↓
Streamlit Dashboard (Accuracy, Drift, Model Changes)
```

---

## 🧰 Components
| Component | Description |
|------------|-------------|
| `kafka_cluster/` | Kafka setup, producer & consumer scripts |
| `capymoa_automl/` | Online learning, drift detection, tuning, metrics |
| `dashboard/` | Streamlit dashboard for real-time visualization |
| `datasets/` | Sample datasets for simulation |
| `run_all.sh` | Shell script to launch the entire pipeline |

---

## 🚀 Quickstart

### 1️⃣ Start Kafka Cluster
```bash
cd kafka_cluster
docker-compose up -d
```

### 2️⃣ Launch Producer and Consumer

```bash
python3 kafka_cluster/producer.py &
python3 kafka_cluster/consumer.py &
```

### 3️⃣ Start Dashboard

```bash
cd dashboard
streamlit run app.py
```

### 4️⃣ Run Everything at Once

```bash
bash run_all.sh
```

---

## 📊 Dashboard Features

* **Accuracy over Time:** Real-time performance updates.
* **Drift Events:** Visual alerts when drift is detected.
* **Model Changes:** Current model displayed dynamically.
* **Metric Charts:** Rolling mean accuracy visualization.

---

## 📈 Extendability

You can easily extend this system by:

* Adding **new learners** in `model_selector.py`.
* Implementing **advanced hyperparameter tuning** in `tuner.py`.
* Streaming **custom datasets** via the producer.

---

## 📚 References

* [CapyMOA GitHub](https://github.com/adaptive-machine-learning/CapyMOA)
* [CapyMOA API Docs](https://capymoa.org/api/)
* [Apache Kafka](https://kafka.apache.org/)
* [Streamlit](https://streamlit.io/)

