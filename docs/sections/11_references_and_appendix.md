# References and Appendices

## References (Suggested)
- scikit-learn documentation: Pipelines, preprocessing, and classifiers.
- FastAPI documentation: request validation, path operations, OpenAPI generation.
- pandas documentation: CSV loading and data handling.

## Appendix A: API Schema (Summary)
### A.1 `/health`
- Method: GET
- Response: JSON `{ status, model_loaded, model_path }`

### A.2 `/predict`
- Method: POST
- Request JSON fields:
  - Gender, Married, Dependents, Education, Self_Employed
  - ApplicantIncome, CoapplicantIncome, LoanAmount, Loan_Amount_Term
  - Credit_History, Property_Area
- Response JSON fields:
  - prediction: "Y" or "N"
  - probability_approved: float (optional)

## Appendix B: Example Payloads
### B.1 Approved-like Case (Example)
```json
{
  "Gender": "Male",
  "Married": "Yes",
  "Dependents": "0",
  "Education": "Graduate",
  "Self_Employed": "No",
  "ApplicantIncome": 5000,
  "CoapplicantIncome": 0,
  "LoanAmount": 128,
  "Loan_Amount_Term": 360,
  "Credit_History": 1.0,
  "Property_Area": "Urban"
}
```

### B.2 Rejected-like Case (Example)
```json
{
  "Gender": "Female",
  "Married": "No",
  "Dependents": "2",
  "Education": "Not Graduate",
  "Self_Employed": "Yes",
  "ApplicantIncome": 2000,
  "CoapplicantIncome": 0,
  "LoanAmount": 180,
  "Loan_Amount_Term": 360,
  "Credit_History": 0.0,
  "Property_Area": "Rural"
}
```

## Appendix C: Troubleshooting
- **Model not loaded**: run training first:
  - `python src/train.py --data data/loan_prediction.csv`
- **422 validation error**: ensure all input fields are present in UI / payload.
- **UI not loading**: confirm API is running and `ui/` folder exists.

## Appendix D: How to Generate the Word (.docx) File
Install docx dependency:

```bash
pip install python-docx
```

Generate the documentation:

```bash
python docs/export_docx.py
```

Output file:
- `docs/Loan_Approval_Prediction_Documentation.docx`

