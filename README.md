# House Price Prediction

A clean Python machine learning project for predicting house prices with preprocessing, regression modeling, evaluation metrics, and a simple Streamlit web UI.

## Features

- Data preprocessing for numeric and categorical columns
- Train/test split with reproducible results
- Regression model using a `RandomForestRegressor`
- Evaluation metrics: MAE, RMSE, and R2 score
- Saved model pipeline for reuse
- Simple web UI for interactive price prediction

## Project Structure

```text
house price prediction/
├── app.py
├── data/
│   └── sample_house_prices.csv
├── models/
│   └── .gitkeep
├── requirements.txt
├── README.md
└── src/
    ├── __init__.py
    ├── config.py
    ├── predict.py
    ├── preprocess.py
    └── train.py
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python -m src.train
```

The training script prints evaluation metrics and saves the trained pipeline to:

```text
models/house_price_pipeline.joblib
```

## Run the Web UI

On Windows, the easiest way is to double-click:

```text
run_app.bat
```

This installs dependencies, trains the model, and starts the Streamlit app.

Or train the model first, then start Streamlit manually:

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit in your browser.

## Use a Custom Dataset

You can train on your own CSV file if it contains the expected columns:

- `area_sqft`
- `bedrooms`
- `bathrooms`
- `stories`
- `parking`
- `age_years`
- `location`
- `condition`
- `price`

Run:

```bash
python -m src.train --data-path path\to\your_dataset.csv
```

## Notes

This project uses a small sample dataset for demonstration. For production-quality predictions, train with a larger, recent, location-specific dataset.
