from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import numpy as np
import pandas as pd
import io

from src.predictor import predict_solubility
from src.smiles_detector import detect_smiles_column


# Create FastAPI application
app = FastAPI(
    title="Solubility Prediction API",
    version="1.0"
)


# Single SMILES input schema
class Molecule(BaseModel):
    smiles: str


# Batch SMILES input schema
class MoleculeBatch(BaseModel):
    smiles_list: list[str]


# Health check endpoint
@app.get("/")
def home():
    return {
        "message": "Solubility backend is running"
    }


# Single prediction endpoint
@app.post("/predict")
def predict(molecule: Molecule):

    try:
        result = predict_solubility(
            molecule.smiles
        )

        if np.isnan(result):
            return {
                "status": "error",
                "message": "Invalid SMILES provided"
            }

        return {
            "status": "success",
            "smiles": molecule.smiles,
            "predicted_solubility": float(result)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


# Batch prediction endpoint
@app.post("/predict_batch")
def predict_batch(batch: MoleculeBatch):

    results = []

    for smiles in batch.smiles_list:

        try:
            prediction = predict_solubility(smiles)

            if np.isnan(prediction):
                results.append({
                    "smiles": smiles,
                    "predicted_solubility": None,
                    "status": "invalid smiles"
                })

            else:
                results.append({
                    "smiles": smiles,
                    "predicted_solubility": float(prediction),
                    "status": "success"
                })

        except Exception as e:

            results.append({
                "smiles": smiles,
                "predicted_solubility": None,
                "status": str(e)
            })

    return {
        "total_molecules": len(batch.smiles_list),
        "results": results
    }
    
    
@app.post("/predict_csv")
def predict_csv(file: UploadFile = File(...)):

    try:
        contents = file.file.read()

        # First try reading as a normal CSV with headers
        df = pd.read_csv(io.BytesIO(contents))

        smiles_col = detect_smiles_column(df)

        # If no SMILES column is detected,
        # assume the file has no header and only SMILES values
        if smiles_col is None:

            df = pd.read_csv(
                io.BytesIO(contents),
                header=None
            )

            smiles_col = df.columns[0]

        results = []

        for smiles in df[smiles_col]:

            prediction = predict_solubility(
                str(smiles)
            )

            if np.isnan(prediction):
                results.append(None)

            else:
                results.append(
                    float(prediction)
                )

        df["predicted_solubility"] = results

        return {
            "status": "success",
            "total_molecules": len(df),
            "results": df.to_dict(
                orient="records"
            )
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }
        
        

@app.post("/predict_smi")
def predict_smi(file: UploadFile = File(...)):

    try:
        contents = file.file.read().decode("utf-8")

        smiles_list = (
            contents
            .splitlines()
        )

        results = []

        for smiles in smiles_list:

            prediction = predict_solubility(
                smiles.strip()
            )

            if np.isnan(prediction):

                results.append({
                    "smiles": smiles,
                    "prediction": None,
                    "status": "invalid"
                })

            else:

                results.append({
                    "smiles": smiles,
                    "prediction": float(prediction),
                    "status": "success"
                })

        return {
            "status": "success",
            "total_molecules": len(results),
            "results": results
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }
        
        
@app.post("/predict_txt")
def predict_txt(file: UploadFile = File(...)):

    try:
        contents = file.file.read().decode("utf-8")

        smiles_list = contents.splitlines()

        results = []

        for smiles in smiles_list:

            smiles = smiles.strip()

            if not smiles:
                continue

            prediction = predict_solubility(smiles)

            if np.isnan(prediction):

                results.append({
                    "smiles": smiles,
                    "predicted_solubility": None,
                    "status": "invalid"
                })

            else:

                results.append({
                    "smiles": smiles,
                    "predicted_solubility": float(prediction),
                    "status": "success"
                })


        return {
            "status": "success",
            "total_molecules": len(results),
            "results": results
        }


    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }
        
        
@app.post("/predict_excel")
def predict_excel(file: UploadFile = File(...)):

    try:
        
        contents= file.file.read()

        df = pd.read_excel(io.BytesIO(contents))

        smiles_col = detect_smiles_column(df)

        if smiles_col is None:
            smiles_col = df.columns[0]


        predictions = []

        for smiles in df[smiles_col]:

            prediction = predict_solubility(
                str(smiles)
            )

            if np.isnan(prediction):
                predictions.append(None)

            else:
                predictions.append(
                    float(prediction)
                )


        df["predicted_solubility"] = predictions


        return {
            "status": "success",
            "total_molecules": len(df),
            "results": df.to_dict(
                orient="records"
            )
        }


    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }