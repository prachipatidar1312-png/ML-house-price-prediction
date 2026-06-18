# House Price Prediction Using Machine Learning in Python

## Introduction

House prices are influenced by many factors, including property size, location, number of rooms, parking availability, age, and overall condition. For buyers, sellers, and real estate analysts, estimating a fair price can be difficult when these factors interact in complex ways.

This project demonstrates how machine learning can be used to predict house prices from structured property data. It includes data preprocessing, model training, evaluation metrics, model persistence, and a simple web interface where users can enter house details and receive an estimated price.

The goal of this project is not only to build a regression model, but also to create a clean end-to-end machine learning workflow that is easy to understand, run, and extend.

## Problem Statement

The objective of this project is to predict the selling price of a house based on its features.

Given property details such as:

- Area in square feet
- Number of bedrooms
- Number of bathrooms
- Number of stories
- Parking spaces
- Property age
- Location type
- Property condition

the model predicts an estimated house price.

This is a supervised machine learning regression problem because the target variable, `price`, is continuous.

## Dataset

The project uses a sample house price dataset stored as a CSV file:

```text
data/sample_house_prices.csv
```

The dataset contains both numerical and categorical features.

### Dataset Columns

| Column | Description |
| --- | --- |
| `area_sqft` | Total area of the house in square feet |
| `bedrooms` | Number of bedrooms |
| `bathrooms` | Number of bathrooms |
| `stories` | Number of floors/stories |
| `parking` | Number of parking spaces |
| `age_years` | Age of the property in years |
| `location` | Location category: Rural, Suburban, or Urban |
| `condition` | Property condition: Poor, Fair, Good, or Excellent |
| `price` | Target variable, the house price |

The included dataset is useful for demonstrating the full machine learning pipeline. For production use, the model should be trained on a larger and more location-specific dataset.

## Data Preprocessing

Before training the model, the data is cleaned and transformed using a preprocessing pipeline.

The preprocessing step handles two types of features:

### Numerical Features

Numerical columns include:

```text
area_sqft, bedrooms, bathrooms, stories, parking, age_years
```

For numerical data, the pipeline applies:

- Missing value imputation using the median
- Feature scaling using `StandardScaler`

### Categorical Features

Categorical columns include:

```text
location, condition
```

For categorical data, the pipeline applies:

- Missing value imputation using the most frequent value
- One-hot encoding using `OneHotEncoder`

Using a scikit-learn `ColumnTransformer` keeps preprocessing clean, reusable, and consistent during both training and prediction.

## Model Building

The model is built using a scikit-learn `Pipeline` that combines preprocessing and regression into one object.

The regression algorithm used is:

```text
RandomForestRegressor
```

Random Forest was chosen because it works well with tabular data, captures non-linear relationships, handles mixed feature importance patterns, and usually performs strongly without heavy feature engineering.

The model pipeline includes:

1. Preprocessing numeric and categorical features
2. Training a `RandomForestRegressor`
3. Saving the trained pipeline using `joblib`

After training, the model is saved to:

```text
models/house_price_pipeline.joblib
```

This saved model can then be loaded by the web application for real-time predictions.

## Evaluation Metrics

Since this is a regression problem, the model is evaluated using common regression metrics.

### Mean Absolute Error

Mean Absolute Error, or MAE, measures the average absolute difference between actual and predicted prices.

A lower MAE means the model's predictions are closer to the actual values.

### Root Mean Squared Error

Root Mean Squared Error, or RMSE, penalizes larger errors more heavily than MAE.

This metric is useful when large prediction mistakes are especially important.

### R2 Score

R2 score measures how much of the variation in house prices is explained by the model.

An R2 score closer to `1.0` indicates better performance.

## Results

After training the model on the sample dataset, the model achieved the following results:

| Metric | Value |
| --- | ---: |
| MAE | 60,701.23 |
| RMSE | 64,638.16 |
| R2 Score | 0.950 |

These results show that the model performs well on the sample dataset. However, because the dataset is small and synthetic/demo-oriented, these results should be interpreted as a project demonstration rather than a production benchmark.

## Screenshots

Add your project screenshots in this section before publishing.

### Web App Home Screen

![House Price Prediction Web App Home](screenshots/home.png)

### Input Form

![House Details Input Form](screenshots/input-form.png)

### Prediction Result

![Predicted House Price Result](screenshots/prediction-result.png)

## Tech Stack

This project uses the following tools and libraries:

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- PowerShell and Batch scripts for easy local startup on Windows

## How to Run

Clone the project repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd house-price-prediction
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python -m src.train
```

Run the Streamlit app:

```bash
streamlit run app.py
```

On Windows, you can also start everything with:

```text
run_app.bat
```

Then open:

```text
http://localhost:8501
```

## GitHub Link

You can find the complete source code here:

```text
GitHub Repository: YOUR_GITHUB_REPOSITORY_URL
```

Replace the placeholder above with your actual GitHub repository link before publishing.

## Conclusion

This House Price Prediction project demonstrates a complete machine learning workflow in Python. It covers dataset loading, preprocessing, model training, evaluation, model saving, and deployment through a simple Streamlit web interface.

The project is beginner-friendly but still follows clean machine learning practices by using reusable pipelines and separating training, preprocessing, prediction, and UI logic into different files.

It is a strong portfolio project because it shows not only model building, but also practical deployment through an interactive web app.

## Future Improvements

This project can be improved in several ways:

- Use a larger real-world housing dataset
- Add more features such as city, zip code, lot size, furnishing status, and nearby amenities
- Compare multiple regression models such as Linear Regression, XGBoost, Gradient Boosting, and CatBoost
- Add hyperparameter tuning with GridSearchCV or RandomizedSearchCV
- Include feature importance visualization
- Add model explainability using SHAP
- Store predictions in a database
- Add user authentication for a production version
- Deploy the app on Streamlit Community Cloud, Render, or Hugging Face Spaces

With these improvements, the project can evolve from a learning project into a more realistic real estate price estimation tool.
