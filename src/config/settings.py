from __future__ import annotations

from pathlib import Path


SEED = 42

ROOT_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = ROOT_DIR / "src"

DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
DATASET_FILENAME = "Crop_recommendation.csv"
DATASET_PATH = RAW_DATA_DIR / DATASET_FILENAME

KB_FILENAME = "kb.pl"
KB_PATH = SRC_DIR / "core" / KB_FILENAME

RESULTS_DIR = ROOT_DIR / "results"
PIPELINE_RUN_FILENAME = "pipeline_run_summary.json"
ML_METRICS_FILENAME = "ml_metrics_summary.csv"
CSP_BENCHMARK_FILENAME = "csp_benchmark.csv"

CV_SPLITS = 10
CV_REPEATS = 3

RF_N_ESTIMATORS = 100
RF_MAX_DEPTH = 12
RF_CRITERION = "entropy"

KNN_NEIGHBORS = 5
KNN_WEIGHTS = "distance"

GRID_ROWS = 3
GRID_COLS = 3
TOP_K_CANDIDATES = 3

CSP_TIMEOUT_SECONDS = 60.0
CSP_BENCHMARK_SIZES = (10, 50, 100)
