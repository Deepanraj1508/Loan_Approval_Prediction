from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Tuple

import joblib
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

try:
    # When running as a script: `python src/train.py`
    from utils import evaluate_model, load_data
except ImportError:  # pragma: no cover
    # When running as a module: `python -m src.train`
    from .utils import evaluate_model, load_data


FEATURE_COLUMNS = [
    "person_age",
    "person_gender",
    "person_education",
    "person_income",
    "person_emp_exp",
    "person_home_ownership",
    "loan_amnt",
    "loan_intent",
    "loan_int_rate",
    "loan_percent_income",
    "cb_person_cred_hist_length",
    "credit_score",
    "previous_loan_defaults_on_file",
]
TARGET_COLUMN = "loan_status"


def build_pipeline() -> Pipeline:
    """Create a single pipeline that works for train + inference."""
    categorical_features = [
        "person_gender",
        "person_education",
        "person_home_ownership",
        "loan_intent",
        "previous_loan_defaults_on_file",
    ]
    numeric_features = [
        "person_age",
        "person_income",
        "person_emp_exp",
        "loan_amnt",
        "loan_int_rate",
        "loan_percent_income",
        "cb_person_cred_hist_length",
        "credit_score",
    ]

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("categorical", categorical_transformer, categorical_features),
            ("numeric", numeric_transformer, numeric_features),
        ],
        remainder="drop",
    )

    classifier = LogisticRegression(max_iter=2000, n_jobs=None)

    return Pipeline(
        steps=[
            ("preprocess", preprocessor),
            ("model", classifier),
        ]
    )


def train_model(df: pd.DataFrame) -> Tuple[Pipeline, pd.DataFrame, pd.Series]:
    """
    Train a loan approval prediction model.

    Returns:
      (pipeline, X_test_raw, y_test)
    """
    missing = [c for c in (FEATURE_COLUMNS + [TARGET_COLUMN]) if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset missing required columns: {missing}")

    X = df[FEATURE_COLUMNS].copy()
    y = df[TARGET_COLUMN].copy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    return pipeline, X_test, y_test


def train_and_save(
    data_path: str,
    model_path: str = "artifacts/model.joblib",
    metadata_path: str = "artifacts/metadata.json",
) -> Dict[str, float]:
    """Train pipeline and write artifacts to disk."""
    df = load_data(data_path)

    pipeline, X_test, y_test = train_model(df)
    y_pred = pipeline.predict(X_test)
    metrics = evaluate_model(y_test, y_pred)

    model_out = Path(model_path)
    model_out.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, model_out)

    metadata = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "sklearn_version": sklearn.__version__,
        "model_type": "Pipeline(preprocess=ColumnTransformer, model=LogisticRegression)",
        "feature_columns": FEATURE_COLUMNS,
        "target_column": TARGET_COLUMN,
        "metrics": metrics,
        "data_path": data_path,
    }
    metadata_out = Path(metadata_path)
    metadata_out.parent.mkdir(parents=True, exist_ok=True)
    metadata_out.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    return metrics


def _parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Train and save loan approval model.")
    p.add_argument("--data", default="data/loan_data.csv", help="Path to CSV dataset")
    p.add_argument("--model-out", default="artifacts/model.joblib", help="Output .joblib model path")
    p.add_argument("--metadata-out", default="artifacts/metadata.json", help="Output metadata JSON path")
    return p.parse_args()


if __name__ == "__main__":
    args = _parse_args()
    metrics = train_and_save(args.data, args.model_out, args.metadata_out)
    print("Training complete. Metrics:")
    print(json.dumps(metrics, indent=2))