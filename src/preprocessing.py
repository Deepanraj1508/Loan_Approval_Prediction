import pandas as pd

def clean_data(df):
    """Clean and preprocess loan prediction data"""
    # Drop identifier columns if present
    for col in ("Loan_ID",):
        if col in df.columns:
            df = df.drop(col, axis=1)
    
    # Fill missing values in categorical columns with mode
    categorical_cols = ['Gender', 'Married', 'Dependents', 'Self_Employed']
    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].mode()[0])
    
    # Fill missing values in numerical columns
    if 'LoanAmount' in df.columns:
        df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].median())
    if 'Loan_Amount_Term' in df.columns:
        df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].mode()[0])
    if 'Credit_History' in df.columns:
        df['Credit_History'] = df['Credit_History'].fillna(df['Credit_History'].mode()[0])
    
    # Remove outliers from ApplicantIncome and CoapplicantIncome
    if 'ApplicantIncome' in df.columns:
        df = remove_outliers(df, 'ApplicantIncome')
    if 'CoapplicantIncome' in df.columns:
        df = remove_outliers(df, 'CoapplicantIncome')
    
    return df

def remove_outliers(df, column):
    """Remove outliers using IQR method"""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]