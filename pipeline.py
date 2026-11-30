from pathlib import Path
import sqlite3
import pandas as pd

def normalize_claims(frame):
    df = frame.copy()
    df.columns = [c.strip().lower() for c in df.columns]
    for c in ["claim_id", "patient_id", "provider_id", "status"]:
        df[c] = df[c].astype("string").str.strip()
    df["service_date"] = pd.to_datetime(df["service_date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df = df.drop_duplicates("claim_id", keep="first")
    valid = (df["claim_id"].notna() & (df["claim_id"] != "") &
             df["patient_id"].notna() & (df["patient_id"] != "") &
             df["provider_id"].notna() & (df["provider_id"] != "") &
             df["service_date"].notna() & df["amount"].notna() & (df["amount"] >= 0))
    return df[valid].copy(), df[~valid].copy()

def run_pipeline(data_dir, output_dir):
    data_dir, output_dir = Path(data_dir), Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    clean, rejected = normalize_claims(pd.read_csv(data_dir / "claims.csv"))
    clean["service_date"] = clean["service_date"].dt.strftime("%Y-%m-%d")
    with sqlite3.connect(output_dir / "healthcare_demo.db") as conn:
        clean.to_sql("claims", conn, if_exists="replace", index=False)
        summary = pd.read_sql_query("SELECT status, COUNT(*) AS claim_count, ROUND(SUM(amount),2) AS total_amount FROM claims GROUP BY status", conn)
    rejected.to_csv(output_dir / "rejected_claims.csv", index=False)
    summary.to_csv(output_dir / "claims_summary.csv", index=False)
    return {"loaded": len(clean), "rejected": len(rejected)}
