import pandas as pd
import numpy as np
from scipy.stats import zscore

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print("Error: File not found.")
        return pd.DataFrame()
    except Exception as e:
        print(f"Unexpected error: {e}")
        return pd.DataFrame()

def calculate_risk_scores(df):
    df['z_credit'] = zscore(df['credit_score'])
    df['z_income'] = zscore(df['income'])
    df['z_loans'] = zscore(df['existing_loans'])
    
    # Lower credit score and income = higher risk
    df['risk_score'] = (-(df['z_credit']) + (-df['z_income']) + df['z_loans']) / 3
    df['eligibility'] = np.where(df['risk_score'] > 1, 'High Risk',
                          np.where(df['risk_score'] > 0, 'Moderate Risk', 'Low Risk'))
    return df

def export_results(df, output_path):
    try:
        df[['applicant_id', 'risk_score', 'eligibility']].to_csv(output_path, index=False)
    except Exception as e:
        print(f"Error saving file: {e}")
