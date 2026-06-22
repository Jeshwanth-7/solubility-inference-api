# Solubility Prediction API

## Overview

This repository contains a FastAPI-based machine learning inference backend for predicting aqueous solubility from molecular SMILES.

The backend performs:
- Molecular feature generation using RDKit and Mordred
- Feature alignment with trained model features
- Solubility prediction using a trained LightGBM pipeline

---

## Project Structure

```
solubility_inference_api/
│
├── app_api.py                 # FastAPI REST API
├── src/
│   ├── predictor.py           # ML inference logic
│   ├── feature_generator.py   # Molecular feature generation
│   └── smiles_detector.py     # Detects SMILES columns
│
├── artifacts/
│   ├── best_lgbm_pipeline.pkl
│   └── final_feature_columns.pkl
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone git clone https://github.com/Jeshwanth-7/solubility-inference-api.git
cd solubility_inference_api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn app_api:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

## Available API Endpoints

### Health Check

```
GET /
```

Checks whether the backend is running.

---

### Single SMILES Prediction

```
POST /predict
```

Input:

```json
{
    "smiles": "CCO"
}
```

---

### Batch SMILES Prediction

```
POST /predict_batch
```

Input:

```json
{
    "smiles_list": [
        "CCO",
        "CCN",
        "CCCC"
    ]
}
```

---

### File-Based Predictions

```
POST /predict_csv
POST /predict_smi
POST /predict_txt
POST /predict_excel
```

Supports:
- CSV files
- SMI files
- TXT files
- Excel files

---

## Inference Flow

```
User Input
     |
FastAPI Endpoint
     |
predict_solubility()
     |
Feature Generation
     |
LightGBM Pipeline
     |
Predicted Solubility
     |
JSON Response
```

---

## Notes

This repository contains only the ML serving layer.

Model training, data preprocessing, and experimentation code are maintained separately from the deployment backend.
