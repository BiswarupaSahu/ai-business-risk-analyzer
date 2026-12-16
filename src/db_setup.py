#Loads the CSV into SQLite and runs SQL queries to catch duplicate invoices before Pandas processes the rest.
import sqlite3
import pandas as pd

DB_PATH = "risk_system.db"

def ingest_and_query(csv_path: str):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_csv(csv_path)
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    # SQL-level check: find duplicate invoice IDs
    dup_query = """
    SELECT invoice_id, COUNT(*) as occurrences
    FROM transactions
    GROUP BY invoice_id
    HAVING COUNT(*) > 1;
    """
    duplicates_df = pd.read_sql_query(dup_query, conn)
    full_df = pd.read_sql_query("SELECT * FROM transactions;", conn)
    conn.close()
    return full_df, duplicates_df