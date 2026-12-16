import streamlit as st
import pandas as pd
from src.db_setup import ingest_and_query
from src.analyzer import analyze_data
from src.ai_reporter import generate_executive_report

st.set_page_config(page_title="AI Risk & Data Quality System", layout="wide")
st.title("AI-Powered Business Risk & Data Quality System")
st.caption("Automated SQL Ingestion • Hybrid Rule + Isolation Forest Risk Scoring • Gemini Executive Insights")

uploaded_file = st.file_uploader("Upload Transaction CSV (or use default dataset)", type=["csv"])
csv_source = uploaded_file if uploaded_file is not None else "data/raw_transactions.csv"

try:
    full_df, dup_df = ingest_and_query(csv_source)
    scored_df, high_risk_df, stats = analyze_data(full_df, dup_df)

    # 1. Top KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Data Quality Health", f"{stats['dq_score']}%")
    col2.metric("Total At-Risk Value", f"₹{stats['at_risk_value_inr']:,.2f}")
    col3.metric("High-Risk Records", stats["high_risk_count"])
    col4.metric("ML Statistical Outliers", stats["ml_outliers_count"])

    st.divider()

    # 2. Visual Analytics Row
    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        st.subheader("At-Risk Value by Vendor (₹)")
        vendor_risk = high_risk_df.groupby("vendor_name")["amount_inr"].sum()
        st.bar_chart(vendor_risk)

    with chart_col2:
        st.subheader("Data Quality Issue Breakdown")
        dq_breakdown = pd.Series({
            "Duplicate Invoices": stats["duplicate_count"],
            "Missing Customer IDs": stats["missing_id_count"],
            "Invalid Amounts": stats["invalid_amt_count"]
        })
        st.bar_chart(dq_breakdown)

    # 3. High-Risk Table + CSV Export
    st.subheader("Flagged High-Risk & Invalid Records")
    st.dataframe(high_risk_df, use_container_width=True)

    st.download_button(
        label="Download Flagged Audit CSV",
        data=high_risk_df.to_csv(index=False).encode("utf-8"),
        file_name="flagged_risk_audit.csv",
        mime="text/csv"
    )

    st.divider()

    # 4. GenAI Executive Summary
    st.subheader("Executive Risk Briefing")
    if st.button("Generate AI Executive Risk Report"):
        with st.spinner("Analyzing anomalies with Gemini..."):
            report = generate_executive_report(stats)
            st.markdown(report)

except FileNotFoundError:
    st.warning("Run `py data/make_data.py` first or upload a CSV file above.")