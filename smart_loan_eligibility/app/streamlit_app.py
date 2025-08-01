import streamlit as st
from src.loan_risk_model import load_data, calculate_risk_scores, export_results

st.title("Smart Loan Eligibility & Risk Scoring")

uploaded_file = st.file_uploader("Upload Loan Application CSV", type="csv")
if uploaded_file is not None:
    df = load_data(uploaded_file)
    if not df.empty:
        df = calculate_risk_scores(df)
        st.write("Risk Scores:")
        st.dataframe(df[['applicant_id', 'risk_score', 'eligibility']])
        export_results(df, "output/risk_scores.csv")
        st.success("Risk scores exported to output/risk_scores.csv")
