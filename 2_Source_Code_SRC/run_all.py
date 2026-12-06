"""
run_all.py - run the four notebooks in order, from a terminal:

    python src/run_all.py

Each notebook is executed and saved with its outputs. If one fails, the script stops
and shows which notebook failed. Requires: jupyter / nbconvert (see requirements.txt).
"""
import subprocess
import sys
from pathlib import Path

NOTEBOOK_DIR = Path(__file__).resolve().parent.parent / "notebooks"
ORDER = [
    "01_data_loading_and_cleaning.ipynb",
    "02_exploratory_data_analysis.ipynb",
    "03_data_visualization.ipynb",
    "04_random_forest_model.ipynb",
]

for nb in ORDER:
    print(f"\n=== Running {nb} ===", flush=True)
    result = subprocess.run(
        [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
         "--ExecutePreprocessor.timeout=1800", nb],
        cwd=NOTEBOOK_DIR,
    )
    if result.returncode != 0:
        sys.exit(f"FAILED: {nb}. Open it in Jupyter to see the error.")
print("\nAll notebooks finished successfully.")
