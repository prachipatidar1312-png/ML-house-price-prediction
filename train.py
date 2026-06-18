import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from src.config import DATA_PATH, FEATURE_COLUMNS, MODEL_PATH, TARGET_COLUMN
from src.preprocess import build_preprocessor


def load_data(data_path: Path) -> pd.DataFrame:
    """Load and validate the training dataset."""
    data = pd.read_csv(data_path)
    missing_columns = sorted(set(FEATURE_COLUMNS + [TARGET_COLUMN]) - set(data.columns))

    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {missing_columns}")

    return data


def build_model() -> Pipeline:
    """Build the full preprocessing and regression pipeline."""
    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            (
                "regressor",
                RandomForestRegressor(
                    n_estimators=300,
                    random_state=42,
                    min_samples_leaf=2,
                    n_jobs=-1,
                ),
            ),
        ]
    )


def evaluate_model(model: Pipeline, x_test: pd.DataFrame, y_test: pd.Series) -> dict[str, float]:
    """Calculate common regression metrics."""
    predictions = model.predict(x_test)
    mse = mean_squared_error(y_test, predictions)

    return {
        "mae": mean_absolute_error(y_test, predictions),
        "rmse": mse**0.5,
        "r2": r2_score(y_test, predictions),
    }


def train(data_path: Path = DATA_PATH, model_path: Path = MODEL_PATH) -> dict[str, float]:
    """Train, evaluate, and save the house price model."""
    data = load_data(data_path)
    x = data[FEATURE_COLUMNS]
    y = data[TARGET_COLUMN]

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )

    model = build_model()
    model.fit(x_train, y_train)

    metrics = evaluate_model(model, x_test, y_test)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)

    return metrics


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train a house price prediction model.")
    parser.add_argument(
        "--data-path",
        type=Path,
        default=DATA_PATH,
        help="Path to a CSV dataset with house features and price.",
    )
    parser.add_argument(
        "--model-path",
        type=Path,
        default=MODEL_PATH,
        help="Path where the trained model pipeline will be saved.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    training_metrics = train(args.data_path, args.model_path)

    print("Model trained successfully.")
    print(f"MAE:  {training_metrics['mae']:,.2f}")
    print(f"RMSE: {training_metrics['rmse']:,.2f}")
    print(f"R2:   {training_metrics['r2']:.3f}")
    print(f"Saved model to: {args.model_path}")
