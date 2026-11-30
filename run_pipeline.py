from pathlib import Path
from src.pipeline import run_pipeline
ROOT = Path(__file__).parent
if __name__ == "__main__":
    print(run_pipeline(ROOT / "data", ROOT / "output"))
