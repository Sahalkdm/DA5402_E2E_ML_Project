import joblib
import mlflow
import mlflow.sklearn

from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "preprocessed_v1.pkl"
MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "price_model_RF_v1.pkl"

def run():
    X_train, X_test, y_train, y_test, preprocessor = joblib.load(DATA_PATH)

    # mlflow.set_tracking_uri("http://localhost:5000")
    mlflow.set_tracking_uri("http://mlflow:5000")
    mlflow.set_experiment("used-car-price-estimator")

    with mlflow.start_run():

        model = Pipeline(
            steps=[
                ("prep", preprocessor),
                ("model", RandomForestRegressor(
                    n_estimators=300,
                    max_depth=20,
                    random_state=42,
                    n_jobs=-1
                ))
            ]
        )

        model.fit(X_train, y_train)

        preds = model.predict(X_test)

        mae = mean_absolute_error(y_test, preds)
        r2 = r2_score(y_test, preds)

        mlflow.log_param("model", "RandomForest")
        mlflow.log_param("n_estimators", 300)
        mlflow.log_param("max_depth", 20)

        mlflow.log_metric("MAE", mae)
        mlflow.log_metric("R2", r2)

        # mlflow.sklearn.log_model(model, "model")
        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="model",
            registered_model_name="CarPriceModel"
        )

        joblib.dump(model, MODEL_PATH)

        print("Training completed")
        print("MAE:", mae)
        print("R2:", r2)


if __name__ == "__main__":
    run()