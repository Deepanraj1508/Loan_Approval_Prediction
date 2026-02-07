# Loan Approval Prediction System

End-to-end loan approval prediction project:

- Train a reproducible sklearn **Pipeline** (preprocessing + classifier)
- Save model artifacts to `artifacts/`
- Serve predictions via a **FastAPI** backend
- Test the full flow using a minimal **HTML/CSS/JS** frontend

## Project structure

- `data/loan_prediction.csv`: training dataset
- `src/`: training / preprocessing code
- `artifacts/`: saved model (`model.joblib`) and metadata (`metadata.json`)
- `api/`: FastAPI inference service
- `ui/`: static HTML/CSS/JS UI (served by the API)

## Setup

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Optional dev tools:

```bash
pip install -r requirements-dev.txt
```

## Train the model (creates artifacts)

```bash
python src/train.py --data data/loan_prediction.csv
```

This writes:
- `artifacts/model.joblib`
- `artifacts/metadata.json`

## Run the backend (API)

```bash
uvicorn api.app:app --reload --port 8000
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## Run the frontend (UI)

Open the UI in your browser (served by the API):

```bash
open http://127.0.0.1:8000/
```

## Notes

- The loader in `src/utils.py` supports datasets saved *with or without* a leading index column (a common CSV formatting issue for this dataset).