# AI-Powered Business Risk & Data Quality Analysis System

An end-to-end automated data governance and financial risk auditing pipeline built with **Python, SQLite, Pandas, Scikit-Learn, LangChain, Gemini AI, and Streamlit**.

## Key Features
- **SQL Ingestion & Integrity Checks:** Stages incoming transaction logs in SQLite and flags duplicate primary keys.
- **Data Quality Engine:** Evaluates completeness, validity, and uniqueness to compute a live Data Health Score (%).
- **Hybrid Risk Scoring (Rules + ML):** Combines business policy rules with an **Statistical Outlier Detection (IQR)** anomaly detection model to score transactions from 0–100.
- **GenAI Executive Reporter:** Uses **LangChain + Gemini (`gemini-3.5-flash-lite`)** to translate statistical anomalies into plain-English executive briefings and action plans.
- **Interactive Streamlit Dashboard:** Supports custom CSV uploads, visual risk breakdowns, downloadable audit logs, and one-click AI reporting.

## Dashboard Preview

### Risk & Data Quality Overview
![Dashboard Overview](assets/dashboard_overview.png)

### Gemini AI Executive Risk Briefing
![AI Executive Risk Briefing](assets/ai_executive_report.png)

## How to Run Locally
1. Clone the repository and create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt