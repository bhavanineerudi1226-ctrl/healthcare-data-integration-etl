# Healthcare Data Integration & ETL Pipeline
Independent portfolio project using synthetic demo claims only—not an employer project and not real patient data.

## Run
```bash
pip install -r requirements.txt
python run_pipeline.py
```
Reads `data/claims.csv`, validates and deduplicates records, loads valid claims to SQLite, and creates summary/rejected CSV reports in `output/`.
