# Chapter 3: Requirements and Tools

## 3.1 Functional Requirements
- The system shall load the dataset from `data/loan_prediction.csv`.
- The system shall validate the dataset schema (required columns present).
- The system shall preprocess categorical and numeric features consistently.
- The system shall train a binary classifier and evaluate performance.
- The system shall save model artifacts for reuse.
- The system shall expose a REST API endpoint to generate predictions.
- The system shall provide a minimal web UI to test prediction flow.

## 3.2 Non-Functional Requirements
- **Reproducibility**: consistent preprocessing and deterministic train/test split.
- **Usability**: UI should accept applicant details and show a clear decision.
- **Maintainability**: clear folder structure and readable code organization.
- **Portability**: runnable locally on macOS/Windows/Linux with Python environment.

## 3.3 Hardware Requirements (Recommended)
- CPU: Any modern x86/ARM CPU
- RAM: 4 GB minimum (8 GB recommended)
- Storage: 200 MB+ (more if storing datasets/experiments)

## 3.4 Software Requirements
- Python 3.9+ (recommended)
- Packages (via `requirements.txt`):
  - numpy, pandas
  - scikit-learn, joblib
  - fastapi, uvicorn

Documentation export:
- `python-docx` (add it if needed: `pip install python-docx`)

## 3.5 Tools and Libraries
### 3.5.1 Python
Python provides a mature ecosystem for data processing, model training, and deployment.

### 3.5.2 pandas
Used for dataset loading and tabular data manipulation.

### 3.5.3 scikit-learn
Used for preprocessing (imputation, encoding, scaling), model training, evaluation, and Pipeline composition.

### 3.5.4 FastAPI + Uvicorn
Used to serve predictions via a REST API with automatic request validation via Pydantic models.

### 3.5.5 HTML/CSS/JavaScript
Used to implement a minimal browser interface for interactive testing.

