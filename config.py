from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "sample_house_prices.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "house_price_pipeline.joblib"
TARGET_COLUMN = "price"

NUMERIC_FEATURES = [
    "area_sqft",
    "bedrooms",
    "bathrooms",
    "stories",
    "parking",
    "age_years",
]

CATEGORICAL_FEATURES = [
    "location",
    "condition",
]

FEATURE_COLUMNS = NUMERIC_FEATURES + CATEGORICAL_FEATURES
