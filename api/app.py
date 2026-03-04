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
    person_age: float
    person_gender: str = Field(..., description="male/female")
    person_education: str = Field(..., description="Master/High School/Bachelor/Associate/Doctorate")
    person_income: float
    person_emp_exp: float
    person_home_ownership: str = Field(..., description="RENT/OWN/MORTGAGE/OTHER")
    loan_amnt: float
    loan_intent: str = Field(..., description="PERSONAL/EDUCATION/MEDICAL/VENTURE/HOMEIMPROVEMENT/DEBTCONSOLIDATION")
    loan_int_rate: float
    loan_percent_income: float
    cb_person_cred_hist_length: float
    credit_score: float
    previous_loan_defaults_on_file: str = Field(..., description="Yes/No")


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


@app.post("/calculate_approval_status", response_model=PredictionResponse)
def calculate_approval_status(payload: LoanApplication):
    global model
    if model is None:
        # Lazy reload in case the user trained after starting the server.
        model = _load_model(MODEL_PATH)
    if model is None:
        raise HTTPException(
            status_code=503,
            detail=f"Model not found at '{MODEL_PATH}'. Train first: python src/train.py",
        )
    
    print(payload)

    X = pd.DataFrame([payload.model_dump()])

    try:
        pred = model.predict(X)[0]
        proba = None
        if hasattr(model, "predict_proba"):
            probs = model.predict_proba(X)[0]
            # Classes are now [0, 1]
            if hasattr(model, "classes_") and 1 in list(model.classes_):
                y_index = list(model.classes_).index(1)
                proba = float(probs[y_index])
            else:
                proba = float(max(probs))
        return PredictionResponse(prediction=str(pred), probability_approved=proba)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {e}")

