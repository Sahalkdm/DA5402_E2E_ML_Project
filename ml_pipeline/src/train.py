import joblib
import mlflow
import mlflow.sklearn
import mlflow.data
import time
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from pathlib import Path
from utils import load_config, get_path

CONFIG = load_config()

DATA_PATH = get_path(CONFIG["paths"]["processed_data"])
MODEL_PATH = get_path(CONFIG["paths"]["model_path"])

MLFLOW_URI = CONFIG["mlflow"]["uri"]
MLFLOW_EXP_NAME = CONFIG["mlflow"]["experiment"]
MLFLOW_MODEL_NAME = CONFIG["mlflow"]["model_name"]
DATA_VERSION = CONFIG["mlflow"]["data_version"]

config_file_path = get_path("config.yaml")

def run():

    start = time.time()

    X_train, X_test, y_train, y_test, preprocessor = joblib.load(DATA_PATH)

    mlflow.set_tracking_uri(MLFLOW_URI)
    mlflow.set_experiment(MLFLOW_EXP_NAME)

    with mlflow.start_run():

        # model = Pipeline(
        #     steps=[
        #         ("prep", preprocessor),
        #         ("model", RandomForestRegressor(
        #             n_estimators=300,
        #             max_depth=20,
        #             random_state=42,
        #             n_jobs=-1
        #         ))
        #     ]
        # )

        model = Pipeline(
            steps=[
                ("prep", preprocessor),
                ("model", XGBRegressor(
                    n_estimators=500,
                    max_depth=8,
                    learning_rate=0.05,
                    subsample=0.8,
                    colsample_bytree=0.8,
                    objective="reg:squarederror",
                    random_state=42,
                    n_jobs=-1
                ))
            ]
        )

        model.fit(X_train, y_train)

        preds_tr = model.predict(X_train)
        mae_tr = mean_absolute_error(y_train, preds_tr)
        r2_tr = r2_score(y_train, preds_tr)

        preds = model.predict(X_test)

        mae = mean_absolute_error(y_test, preds)
        r2 = r2_score(y_test, preds)

        # mlflow.log_param("model", "RandomForest")
        # mlflow.log_param("n_estimators", 200)
        # mlflow.log_param("max_depth", 20)

        mlflow.log_params({
            "model": "XGBRegressor",
            "n_estimators": 500,
            "max_depth": 8,
            "learning_rate": 0.05,
            "subsample": 0.8,
            "colsample_bytree": 0.8,
            "objective": "reg:squarederror",
            "random_state": 42
        })
        
        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("R2", r2)
        mlflow.log_metric("MAE_Train", mae_tr)
        mlflow.log_metric("R2_Train", r2_tr)

        # mlflow.sklearn.log_model(model, "model")
        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="model",
            registered_model_name=MLFLOW_MODEL_NAME
        )

        joblib.dump(model, MODEL_PATH)

        mlflow.set_tag("dataset_version", f"{DATA_VERSION}")

        dataset = mlflow.data.from_pandas(X_train, source=DATA_PATH, name="training_arrays")
        mlflow.log_input(dataset, context="training")

        mlflow.log_artifact(config_file_path)

        print("Training completed")
        end = time.time()

        print(f"Training Time: {end-start:.2f}s")
        
        print("MAE:", mae)
        print("R2:", r2)
        print("MAE_tr:", mae_tr)
        print("R2_tr:", r2_tr)

if __name__ == "__main__":
    run()