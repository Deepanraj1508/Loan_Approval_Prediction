import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score

def evaluate_model(y_true, y_pred):
    """Calculate and return evaluation metrics"""
    return {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, pos_label=1),
        'recall': recall_score(y_true, y_pred, pos_label=1)
    }

def save_results(results, filepath):
    """Save prediction results to CSV"""
    pd.DataFrame(results).to_csv(filepath, index=False)
    print(f"Results saved to {filepath}")

def load_data(filepath):
    """Load data from CSV with basic validation"""
    required_columns = [
        'person_age', 'person_gender', 'person_education', 'person_income',
        'person_emp_exp', 'person_home_ownership', 'loan_amnt', 'loan_intent',
        'loan_int_rate', 'loan_percent_income', 'cb_person_cred_hist_length',
        'credit_score', 'previous_loan_defaults_on_file', 'loan_status'
    ]
    
    # Some versions of the commonly-used dataset are saved with an extra leading
    # index column; try both read modes and validate expected columns.
    last_err = None
    for read_kwargs in ({"index_col": 0}, {}):
        try:
            df = pd.read_csv(filepath, **read_kwargs)
        except Exception as e:  # pragma: no cover
            last_err = e
            continue

        if all(col in df.columns for col in required_columns):
            return df

    details = (
        f"Missing required columns in dataset. "
        f"Expected at least: {required_columns}. "
        f"Found columns: {list(df.columns) if 'df' in locals() else 'unknown'}."
    )
    raise ValueError(details) from last_err