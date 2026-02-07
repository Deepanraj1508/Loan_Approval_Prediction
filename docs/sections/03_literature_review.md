# Chapter 2: Literature Review

## 2.1 Loan Approval and Credit Risk
Loan approval is closely related to credit risk assessment, where lenders estimate the likelihood that a borrower will repay a loan. Conventional approaches include:

- Rule-based eligibility checks (income thresholds, employment stability, credit history checks)
- Credit score-based evaluation (e.g., bureau scores)
- Expert underwriting (human judgment based on experience and policy)

Machine learning can augment these approaches by learning patterns from historical approvals and outcomes.

## 2.2 Supervised Learning for Classification
Loan approval prediction is typically formulated as a supervised classification problem:

- Input \(X\): applicant features (income, credit history, property area, etc.)
- Output \(y\): label indicating approval decision

Common models used in related problems include:

- Logistic Regression
- Decision Trees / Random Forest
- Gradient Boosting models
- Support Vector Machines

This project adopts a Pipeline-based approach and uses Logistic Regression for its interpretability and reliability on tabular data.

## 2.3 Data Preprocessing in Tabular ML
Real-world loan application data often includes:

- Missing values (unknown credit history, missing loan amounts)
- Mixed feature types (categorical + numeric)
- Non-uniform ranges (income can vary widely)

Standard preprocessing steps include:

- Imputation (median for numeric, most frequent for categorical)
- One-hot encoding for categorical variables
- Feature scaling for numeric variables

## 2.4 Model Deployment Patterns
Modern ML deployment commonly uses:

- Offline training + artifact storage (model files)
- Stateless inference services (REST API)
- Lightweight UIs for testing and demonstration

The key reliability requirement is using the same transformations during training and inference. The sklearn Pipeline ensures this by encapsulating preprocessing and model within a single object.

## 2.5 Summary
The literature supports the choice of a supervised classification approach for approval prediction and emphasizes preprocessing consistency. A Pipeline + API + UI architecture is a widely used pattern for real-world ML systems, particularly for internal decision support tools and educational projects.

