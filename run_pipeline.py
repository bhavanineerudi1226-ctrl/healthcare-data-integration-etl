
from pathlib import Path
from pipeline import run_pipeline

ROOT = Path(__file__).parent

if __name__ == "__main__":
    result = run_pipeline(ROOT, ROOT / "output")
    print(f"Loaded valid claims: {result['loaded']}")
    print(f"Rejected claims: {result['rejected']}")
    print("Healthcare ETL pipeline completed successfully!")
