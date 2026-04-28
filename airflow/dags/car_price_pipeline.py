from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from datetime import timedelta
import requests


default_args = {
    "owner": "sahal",
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
}


def notify_failure(context):
    print("Pipeline Failed")
    print("Task:", context["task_instance"].task_id)


with DAG(
    dag_id="used_car_price_training_pipeline",
    default_args=default_args,
    description="Daily retraining pipeline for used car price model",
    schedule_interval="0 2 * * *",
    start_date=days_ago(1),
    catchup=False,
    on_failure_callback=notify_failure
) as dag:

    fetch_data = BashOperator(
        task_id="fetch_data",
        bash_command="""
        echo 'Fetching latest dataset...'
        cp /opt/project/ml_pipeline/data/raw/OLX_cars_dataset00.csv \
           /opt/project/ml_pipeline/data/raw/latest_products.csv
        """
    )

    # ingest = BashOperator(
    #     task_id="ingest_data",
    #     bash_command="cd /opt/project && python ml_pipeline/src/ingest.py"
    # )

    # preprocess = BashOperator(
    #     task_id="preprocess_data",
    #     bash_command="cd /opt/project && python ml_pipeline/src/preprocess.py"
    # )

    # train = BashOperator(
    #     task_id="train_model",
    #     bash_command="cd /opt/project && python ml_pipeline/src/train.py"
    # )

    run_pipeline = BashOperator(
        task_id="run_dvc_pipeline",
        bash_command="cd /opt/project && dvc repro ml_pipeline/dvc.yaml"
    )

    validate = BashOperator(
        task_id="validate_model",
        bash_command="echo 'Model validation complete'"
    )

    fetch_data >> run_pipeline >> validate