# Smart Product Price Estimation System 🚗

An end-to-end MLOps project that predicts the fair selling price of used cars (OLX-style AI marketplace pricing assistant).

## 📌 Project Overview

Many users overprice or underprice used vehicles while listing them online.  
This project uses Machine Learning + MLOps practices to estimate a fair market selling price based on vehicle details.

### Features

- 🚗 Used Car Price Prediction
- ⚡ FastAPI backend for inference
- 🎨 Streamlit frontend UI
- 🔁 Airflow pipeline for retraining
- 📦 DVC for data/model versioning
- 📊 MLflow for experiment tracking
- 📈 Prometheus + Grafana monitoring
- 🐳 Docker Compose deployment

---

## 🏗️ Project Architecture

Frontend (Streamlit) → REST API (FastAPI) → Trained ML Model

Training Pipeline:

Airflow → DVC Pipeline → Preprocess → Train → MLflow

Monitoring:

Prometheus → Grafana

---

## 📁 Project Structure

```text
smart-price-estimator/
├── app/                    # FastAPI backend
├── frontend/               # Streamlit UI
├── airflow/                # Airflow config / Dockerfile
├── dags/                   # Airflow DAGs
├── ml_pipeline/
│   ├── src/                # ingest.py / preprocess.py / train.py
│   ├── data/
│   ├── models/
│   └── dvc.yaml
├── monitoring/
│   ├── prometheus.yml
│   └── alert_rules.yml
├── docs/
│   └── Final_Project_Report.pdf
├── docker-compose.yml
├── config.yaml
└── README.md
```

---

## ⚙️ Prerequisites

Install:

- Docker Desktop
- Git
- (Optional) Python 3.10+

---

## 🚀 How to Run the Project

## 1️⃣ Clone Repository

```bash
git clone <your-repository-url>
cd smart-price-estimator
```

## 2️⃣ Start All Services

```bash
docker compose up --build
```

This starts:

- FastAPI Backend → http://localhost:8000
- Streamlit Frontend → http://localhost:8501
- MLflow → http://localhost:5000
- Airflow → http://localhost:8080
- Prometheus → http://localhost:9090
- Grafana → http://localhost:3001

---

## 👤 Airflow Login

```text
Username: admin
Password: admin
```

---

## 🎯 How to Use

1. Open frontend:

```text
http://localhost:8501
```

2. Enter:

- Company
- Model
- Year
- KM Driven
- Fuel Type
- Transmission
- Condition
- Registration City
- Seller Location

3. Click **Predict Price**

4. View AI estimated selling price.

---

## Dataset Setup (Required for Retraining Only)

Download the OLX Used Cars dataset and place it here:

ml_pipeline/data/raw/OLX_cars_dataset00.csv

[Dataset Link](https://www.kaggle.com/datasets/abdullahkhanuet22/olx-cars-dataset)

This is required only if you want to run:
- Airflow retraining pipeline
- dvc repro
- model retraining

## 🔁 Retraining Pipeline

Open Airflow:

```text
http://localhost:8080
```

Run DAG:

```text
used_car_price_training_pipeline
```

This executes:

- Data Ingestion
- Preprocessing
- Model Training
- MLflow Logging

---

## 📦 DVC Commands

Check pipeline status:

```bash
dvc status
```

Check remote sync:

```bash
dvc status -c
```

Push artifacts:

```bash
dvc push
```

Reproduce pipeline:

```bash
dvc repro ml_pipeline/dvc.yaml
```

---

## 📊 Monitoring

## Prometheus

```text
http://localhost:9090
```

## Grafana

```text
http://localhost:3001
```

Recommended dashboards:

- API Request Count
- Prediction Latency
- Error Rate
- CPU / Memory

---

## 🧪 API Docs

Swagger UI:

```text
http://localhost:8000/docs
```

---

## 📘 Project Report

See full documentation here:

[Project Report](docs/Final_Project_Report.pdf)
[Project Folder](https://drive.google.com/drive/folders/1f2tvQbcgW7DhjQu2hdGHPftKFS78d0Un?usp=sharing)

If relative links do not open in your platform, browse to:

```text
docs/Final_Project_Report.pdf
```

---

## 🛠️ Common Commands

Restart services:

```bash
docker compose down
docker compose up --build
```

View logs:

```bash
docker compose logs -f
```

Specific service logs:

```bash
docker compose logs -f backend
```

---

## 🧰 Troubleshooting

## Backend not starting

Check model path volume mounting.

## Frontend cannot connect

Ensure backend container is healthy.

## Airflow DAG missing

Verify `dags/` folder mounted correctly.

## MLflow data missing after restart

Use persistent volume for `mlruns/`.

---

## 👨‍💻 Tech Stack

- Python
- Scikit-learn
- XGBoost
- FastAPI
- Streamlit
- Apache Airflow
- DVC
- MLflow
- Prometheus
- Grafana
- Docker Compose

---

## 📄 License

Academic project / educational use.

---

## 🙌 Authors

Sahal


[AI Generated]

