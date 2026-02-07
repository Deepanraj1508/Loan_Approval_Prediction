# Chapter 7: Testing and Validation

## 7.1 Testing Strategy
This project includes the following validation levels:

- **Data validation**: schema checks to ensure required columns exist.
- **Training validation**: hold-out evaluation (train/test split).
- **Inference validation**: loading artifacts and predicting for a sample payload.
- **UI validation**: browser form submission and result rendering.

## 7.2 Model Evaluation Results (Example)
After training, typical metrics reported by `src/train.py` include:

- Accuracy
- Precision (positive label = Approved = Y)
- Recall (positive label = Approved = Y)

Interpretation:

- **High recall** indicates the model captures most truly approved cases.
- **High precision** indicates predicted approvals are mostly correct.

## 7.3 API Testing
### 7.3.1 Health Check
Request:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:
- `status` is `ok`
- `model_loaded` is `true` when artifacts exist

### 7.3.2 Prediction Endpoint
Request example:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "Gender":"Male",
    "Married":"Yes",
    "Dependents":"0",
    "Education":"Graduate",
    "Self_Employed":"No",
    "ApplicantIncome":5000,
    "CoapplicantIncome":0,
    "LoanAmount":128,
    "Loan_Amount_Term":360,
    "Credit_History":1.0,
    "Property_Area":"Urban"
  }'
```

Expected response:

- `prediction`: `Y` or `N`
- `probability_approved`: float between 0 and 1 (if available)

## 7.4 UI Testing
Steps:
- Start the backend: `uvicorn api.app:app --reload --port 8000`
- Open browser: `http://127.0.0.1:8000/`
- Fill form values and click **Predict**

Expected:
- UI shows **Loan Approved** if prediction is `Y`, else **Loan Not Approved**
- Probability shown in percent if returned

## 7.5 Test Case Table (Sample)
- **TC-01**: API health returns OK
  - Input: `GET /health`
  - Expected: JSON contains `status="ok"`
- **TC-02**: Predict works with valid payload
  - Input: valid JSON payload
  - Expected: HTTP 200 with `prediction` field
- **TC-03**: Predict fails with missing field
  - Input: payload missing `Credit_History`
  - Expected: HTTP 422 validation error
- **TC-04**: UI renders decision text
  - Input: use UI and submit
  - Expected: shows Approved / Not Approved text

