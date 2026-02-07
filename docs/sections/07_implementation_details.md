# Chapter 6: Implementation Details

## 6.1 Repository Structure
- `src/`: training utilities, preprocessing, training Pipeline
- `api/`: FastAPI inference service
- `ui/`: static HTML/CSS/JS interface served by the API
- `data/`: dataset
- `artifacts/`: trained model and metadata
- `docs/`: documentation sources and export script

## 6.2 Training Implementation
### 6.2.1 Data Loading
`src/utils.py` provides `load_data(path)` which validates schema and handles the “extra CSV index column” issue by attempting:

- `pd.read_csv(path, index_col=0)`
- fallback to `pd.read_csv(path)`

### 6.2.2 Feature and Target Columns
Training uses explicit columns:

- Feature columns: `Gender, Married, Dependents, Education, Self_Employed, ApplicantIncome, CoapplicantIncome, LoanAmount, Loan_Amount_Term, Credit_History, Property_Area`
- Target column: `Loan_Status`

### 6.2.3 Pipeline Construction
`src/train.py` builds a Pipeline:

- `ColumnTransformer`:
  - categorical: imputer + OneHotEncoder
  - numeric: imputer + StandardScaler
- classifier: LogisticRegression

This ensures identical transformations in training and inference.

### 6.2.4 Train/Test Split
The dataset is split with:

- test size: 20%
- random state: 42
- stratification by label for stable class balance

### 6.2.5 Artifacts
Training produces:

- `artifacts/model.joblib`: serialized sklearn Pipeline
- `artifacts/metadata.json`: training metadata such as sklearn version, feature columns, and evaluation metrics

## 6.3 Backend (FastAPI) Implementation
### 6.3.1 Endpoints
- `GET /health`: returns status and whether model is loaded
- `POST /predict`: accepts applicant fields, returns prediction and approval probability
- `GET /`: redirects to `/ui/` (web interface)
- `GET /ui/*`: serves static UI assets

### 6.3.2 Request Schema Validation
The API defines a `LoanApplication` Pydantic model which validates that all required fields are present and correctly typed.

### 6.3.3 Prediction Output
The API returns:

- `prediction`: string (`Y` or `N`)
- `probability_approved`: optional float in [0, 1] (when supported)

The UI converts `Y/N` into a user-friendly message.

## 6.4 Frontend Implementation (Static)
### 6.4.1 UI Behavior
The UI uses:

- a simple HTML form (selects and numeric inputs)
- fetch API calls to:
  - `/health`
  - `/predict`

### 6.4.2 User-Friendly Output
The UI displays:

- **Loan Approved** if `prediction == "Y"`
- **Loan Not Approved** otherwise
- Probability shown as a percentage when available

Raw JSON is shown under a collapsible “Raw response” section to help debugging.

