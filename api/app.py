from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field


class LoanApplication(BaseModel):
    Gender: str = Field(..., description="Male/Female")
    Married: str = Field(..., description="Yes/No")
    Dependents: str = Field(..., description="0/1/2/3+")
    Education: str = Field(..., description="Graduate/Not Graduate")
    Self_Employed: str = Field(..., description="Yes/No")
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float = Field(..., description="Loan amount (dataset units)")
    Loan_Amount_Term: float = Field(..., description="Term in months")
    Credit_History: float = Field(..., description="0.0 or 1.0")
    Property_Area: str = Field(..., description="Urban/Semiurban/Rural")


class PredictionResponse(BaseModel):
    prediction: str
    probability_approved: Optional[float] = None


def _load_model(model_path: str):
    path = Path(model_path)
    if not path.exists():
        return None
    return joblib.load(path)


MODEL_PATH = os.getenv("MODEL_PATH", "artifacts/model.joblib")
model = _load_model(MODEL_PATH)

app = FastAPI(title="Loan Approval Prediction API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


UI_DIR = os.getenv("UI_DIR", "ui")
if Path(UI_DIR).exists():
    app.mount("/ui", StaticFiles(directory=UI_DIR, html=True), name="ui")


@app.get("/")
def root():
    return RedirectResponse(url="/ui/")


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None, "model_path": MODEL_PATH}


@app.post("/predict", response_model=PredictionResponse)
def predict(payload: LoanApplication):
    global model
    if model is None:
        # Lazy reload in case the user trained after starting the server.
        model = _load_model(MODEL_PATH)
    if model is None:
        raise HTTPException(
            status_code=503,
            detail=f"Model not found at '{MODEL_PATH}'. Train first: python src/train.py",
        )

    X = pd.DataFrame([payload.model_dump()])

    try:
        pred = model.predict(X)[0]
        proba = None
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X)[0]
            # Classes are typically ['N','Y'] but we check defensively
            if hasattr(model, "classes_") and "Y" in list(model.classes_):
                y_index = list(model.classes_).index("Y")
                proba = float(probs[y_index])
            else:
                proba = float(max(probs))
        return PredictionResponse(prediction=str(pred), probability_approved=proba)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {e}")

