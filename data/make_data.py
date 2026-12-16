#Run this once to create data/raw_transactions.csv with realistic Indian B2B/retail transactions and intentional data flaws.
#basically for creating sample data 
import pandas as pd
import numpy as np

np.random.seed(42)
n_rows = 500

df = pd.DataFrame({
    "invoice_id": [f"INV-{1000 + i}" for i in range(n_rows)],
    "customer_id": [f"CUST-{np.random.randint(100, 150)}" for _ in range(n_rows)],
    "vendor_name": np.random.choice(["Apex Logistics", "Nova Tech", "zenith Supply", "Unknown_Vendor"], n_rows, p=[0.4, 0.35, 0.2, 0.05]),
    "amount_inr": np.round(np.random.uniform(5000, 250000, n_rows), 2),
    "tx_date": pd.date_range("2026-01-01", periods=n_rows, freq="2h").strftime("%Y-%m-%d")
})

# Inject intentional Data Quality & Business Risk flaws
df.loc[5, "customer_id"] = np.nan                     # Missing customer ID
df.loc[12, "amount_inr"] = -45000.00                  # Negative amount (DQ error)
df.loc[20, "invoice_id"] = df.loc[19, "invoice_id"]   # Duplicate invoice ID
df.loc[35, ["amount_inr", "vendor_name"]] = [850000.00, "Unknown_Vendor"]  # High-risk anomaly
df.loc[42, "tx_date"] = "2027-05-01"                  # Future date anomaly

df.to_csv("data/raw_transactions.csv", index=False)
print("Generated data/raw_transactions.csv with 500 rows and injected flaws.")