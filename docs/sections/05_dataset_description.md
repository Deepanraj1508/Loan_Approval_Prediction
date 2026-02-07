# Chapter 4: Dataset Description

## 4.1 Dataset Overview
The project uses a loan application dataset stored at:

- `data/loan_prediction.csv`

Each row represents one loan applicant record and includes both input features and the target label `Loan_Status`.

## 4.2 Columns and Meaning
The dataset is expected to include at least the following columns:

- `Gender`: Male/Female
- `Married`: Yes/No
- `Dependents`: 0/1/2/3+
- `Education`: Graduate/Not Graduate
- `Self_Employed`: Yes/No
- `ApplicantIncome`: numeric
- `CoapplicantIncome`: numeric
- `LoanAmount`: numeric (dataset unit)
- `Loan_Amount_Term`: numeric (months)
- `Credit_History`: 0.0 / 1.0 (whether credit history is available and positive)
- `Property_Area`: Urban/Semiurban/Rural
- `Loan_Status`: target label (Y/N)

Some versions of the dataset also contain:

- `Loan_ID`: unique identifier (dropped for training)

## 4.3 Data Quality Observations
Typical issues in this dataset include:

- Missing values in `LoanAmount`, `Loan_Amount_Term`, `Credit_History`, and sometimes categorical columns.
- Mixed numeric ranges (income values can vary greatly).
- Categorical levels such as `Dependents=3+` that must be treated as a category, not numeric.

## 4.4 CSV Formatting Issue (Index Column)
In many cases, the dataset CSV is saved with an extra leading index column. In this repository, the CSV has a leading integer index column before `Loan_ID`.

To make the project robust, the loader `src/utils.py:load_data()` attempts to:

- read the CSV with `index_col=0` and validate columns,
- otherwise fall back to standard CSV reading.

This ensures the training and inference code sees the correct feature columns.

## 4.5 Target Variable
The target variable is `Loan_Status`, where:

- `Y` means approved
- `N` means not approved

This project predicts the label and (when available) reports the probability of approval.

