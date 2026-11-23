# Air Pollution Forecasting

Random Forest models for short-term air pollution prediction, with a Flask API and Google Earth Engine integration.

## Overview

The project contains two supervised models trained on aerosol and meteorological features:

- **Regression:** predicts `future_TOTEXTTAU`, a continuous aerosol optical depth value.
- **Classification:** predicts `is_polluted_future`, a binary pollution indicator.

The cleaned training data is included as `df_clean.csv`. The trained artifacts are `pollution_regression_model.pkl`, `pollution_classification_model.pkl`, and `model_metadata.pkl`.

## Project structure

```text
.
├── app.py                        # Flask API
├── pollution_predictor.py        # Offline predictor using stored features
├── earch_engine_predictor.py     # Predictor using Google Earth Engine data
├── model_training.py             # Random Forest training script
├── predict.py                    # Prediction helper for stored-feature forecasting
├── df_clean.csv                  # Cleaned training data
├── model_metadata.pkl            # Threshold and horizon metadata
└── requirements.txt
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install earthengine-api
earthengine authenticate
```

The Earth Engine integration is an additional dependency and is not listed in `requirements.txt`. Authentication is interactive; complete it once before starting the API.

## Run the API

```bash
python app.py
```

The Flask server listens on `http://127.0.0.1:5000`.

### Endpoints

| Method | Endpoint | Parameters |
| --- | --- | --- |
| `GET` | `/api/health` | none |
| `POST` | `/api/predict` | JSON body with `start_time` (`YYYY-MM-DD HH:MM`) and optional `hours` |
| `GET` | `/api/getPollutionData` | `start_time`, optional `hours` |
| `GET` | `/api/getWeatherData` | `date`, optional `latitude`, `longitude` |

Example:

```bash
curl -X POST http://127.0.0.1:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"start_time": "2025-10-04 08:00", "hours": 6}'
```

Each prediction includes the timestamp, predicted aerosol value (`AQI_pred`), pollution probability (`prob`), and the binary `polluted` flag.

## Training

```bash
python model_training.py
```

The script prints RMSE and R-squared for the regression model, plus accuracy and a classification report for the classifier.

> **Artifact naming:** `model_training.py` writes `reg_model.pkl` and `clf_model.pkl`, while the inference modules load `pollution_regression_model.pkl` and `pollution_classification_model.pkl`. Rename the training outputs or update the load paths before retraining.

## Known limitations

- The Earth Engine feature builder uses fixed values for some aerosol channels and lag/rolling features. Replace these with retrieved historical values before using the output for scientific or operational decisions.
- The Earth Engine predictor authenticates interactively and targets a specific Earth Engine project. Update the project configuration for your own environment.
- The Earth Engine predictor authenticates during initialization, which can block startup in non-interactive environments.

## Tech stack

Python, scikit-learn, pandas, NumPy, Flask, joblib, Google Earth Engine
