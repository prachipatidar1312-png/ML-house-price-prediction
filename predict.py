from pathlib import Path

import joblib
import pandas as pd

from src.config import FEATURE_COLUMNS, MODEL_PATH


def load_model(model_path: Path = MODEL_PATH):
    """Load a trained model pipeline from disk."""
    if not model_path.exists():
        raise FileNotFoundError(
            f"No trained model found at {model_path}. Run `python -m src.train` first."
        )

    return joblib.load(model_path)


def predict_price(features: dict, model_path: Path = MODEL_PATH) -> float:
    """Predict a single house price from a feature dictionary."""
    model = load_model(model_path)
    input_data = pd.DataFrame([features], columns=FEATURE_COLUMNS)
    prediction = model.predict(input_data)[0]
    return float(prediction)
