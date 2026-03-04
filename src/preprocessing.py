import pandas as pd

def clean_data(df):
    """Clean and preprocess loan prediction data"""
    # Use lowercase columns as per loan_data.csv
    
    # Fill missing values in categorical columns with mode
    categorical_cols = [
        'person_gender', 'person_education', 'person_home_ownership', 
        'loan_intent', 'previous_loan_defaults_on_file'
    ]
    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].mode()[0])
    
    # Fill missing values in numerical columns
    if 'loan_amnt' in df.columns:
        df['loan_amnt'] = df['loan_amnt'].fillna(df['loan_amnt'].median())
    if 'loan_int_rate' in df.columns:
        df['loan_int_rate'] = df['loan_int_rate'].fillna(df['loan_int_rate'].median())
    
    # Remove outliers from person_income
    if 'person_income' in df.columns:
        df = remove_outliers(df, 'person_income')
    
    return df

def remove_outliers(df, column):
    """Remove outliers using IQR method"""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]