FROM apache/airflow:2.9.0

USER airflow

COPY requirements.txt .

RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt