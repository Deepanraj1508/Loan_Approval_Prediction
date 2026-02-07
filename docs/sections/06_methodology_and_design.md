# Chapter 5: Methodology and System Design

## 5.1 Methodology
The project follows an end-to-end applied ML methodology:

- Data loading and schema validation
- Data preprocessing design
- Model training with a reproducible train/test split
- Model evaluation using standard classification metrics
- Artifact saving for reproducible inference
- Deployment as a REST API
- UI testing through a simple browser interface

## 5.2 High-Level Architecture
The architecture is designed to keep training and inference cleanly separated while sharing the same pipeline logic through a saved artifact.

- **Training time**
  - Load dataset
  - Train Pipeline (preprocessing + classifier)
  - Evaluate on test split
  - Save `artifacts/model.joblib` and `artifacts/metadata.json`

- **Inference time**
  - Load `artifacts/model.joblib`
  - Receive JSON payload from client
  - Convert payload to DataFrame
  - Call `pipeline.predict(...)` and optionally `predict_proba(...)`
  - Return JSON response

## 5.3 Data Flow Diagram (Textual)
1. User enters values in web UI form.
2. UI sends POST request to `/predict` as JSON.
3. FastAPI validates schema with Pydantic model.
4. Data is converted into a one-row pandas DataFrame.
5. Pipeline transforms data (impute → one-hot → scale).
6. Model returns predicted class and probability.
7. UI renders “Loan Approved” or “Loan Not Approved”.

## 5.4 Why an sklearn Pipeline?
An sklearn Pipeline is critical for:

- Encapsulating preprocessing and model in one object
- Avoiding mismatch between training and inference transformations
- Simplifying deployment: the API loads one artifact and predicts

## 5.5 Preprocessing Design
### 5.5.1 Categorical Features
Categorical features are transformed with:

- Most-frequent imputation
- OneHotEncoder with `handle_unknown="ignore"`

This ensures that unseen categories during inference do not break prediction.

### 5.5.2 Numeric Features
Numeric features are transformed with:

- Median imputation
- Standard scaling

Scaling helps linear models and can stabilize optimization.

## 5.6 Model Selection Rationale
This project uses **Logistic Regression**:

- Interpretable baseline
- Robust performance for tabular data
- Supports probability output via `predict_proba`

The approach can be extended to other classifiers (RandomForest, GradientBoosting, XGBoost, etc.) if needed.

## 5.7 Evaluation Metrics
The project uses:

- Accuracy: overall correctness
- Precision (Approved=Y): how many predicted approvals were correct
- Recall (Approved=Y): how many true approvals were captured

Depending on business needs, you may prioritize recall (avoid rejecting eligible applicants) or precision (avoid approving risky applicants).

