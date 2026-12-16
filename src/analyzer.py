import pandas as pd
import numpy as np

def analyze_data(df: pd.DataFrame, duplicates_df: pd.DataFrame):
    df = df.copy()
    
    # 1. Data Quality Flags
    df["is_missing_id"] = df["customer_id"].isna()
    df["is_invalid_amt"] = df["amount_inr"] <= 0
    df["is_future_date"] = pd.to_datetime(df["tx_date"]) > pd.Timestamp.today()
    df["is_duplicate"] = df["invoice_id"].isin(duplicates_df["invoice_id"])

    dq_issues = (
        df["is_missing_id"].sum()
        + df["is_invalid_amt"].sum()
        + df["is_future_date"].sum()
        + df["is_duplicate"].sum()
    )
    dq_score = round(max(0, 100 - (dq_issues / len(df)) * 100), 2)

    # 2. Statistical Anomaly Detection (Modified Z-Score / IQR Outlier Detection)
    valid_amounts = df.loc[df["amount_inr"] > 0, "amount_inr"]
    q1 = valid_amounts.quantile(0.25)
    q3 = valid_amounts.quantile(0.75)
    iqr = q3 - q1
    upper_fence = q3 + 1.5 * iqr
    df["stat_outlier"] = df["amount_inr"] > upper_fence

    # 3. Hybrid Business Risk Scoring (Policy Rules + Statistical Outliers = 0 to 100)
    df["risk_score"] = 0
    df.loc[df["amount_inr"] > 500000, "risk_score"] += 35
    df.loc[df["vendor_name"] == "Unknown_Vendor", "risk_score"] += 30
    df.loc[df["is_duplicate"] | df["is_invalid_amt"] | df["is_missing_id"], "risk_score"] += 25
    df.loc[df["stat_outlier"], "risk_score"] += 20
    df["risk_score"] = df["risk_score"].clip(upper=100)

    high_risk_df = df[df["risk_score"] >= 70].sort_values(by="risk_score", ascending=False)
    
    summary_stats = {
        "total_rows": len(df),
        "dq_score": dq_score,
        "duplicate_count": int(df["is_duplicate"].sum()),
        "missing_id_count": int(df["is_missing_id"].sum()),
        "invalid_amt_count": int(df["is_invalid_amt"].sum()),
        "ml_outliers_count": int(df["stat_outlier"].sum()),
        "high_risk_count": len(high_risk_df),
        "at_risk_value_inr": float(high_risk_df["amount_inr"].clip(lower=0).sum()),
        "top_5_risks": high_risk_df[["invoice_id", "vendor_name", "amount_inr", "risk_score", "stat_outlier"]].head(5).to_dict(orient="records")
    }
    return df, high_risk_df, summary_stats