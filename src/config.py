"""Central project configuration."""
from pathlib import Path

# Project root = folder containing data/, src/, tests/, etc.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

DOCUMENTS_FILE = DATA_DIR / "MED.ALL"
QUERIES_FILE = DATA_DIR / "MED.QRY"
QRELS_FILE = DATA_DIR / "MED.REL"

# Parameters explicitly specified by LAB5.pdf.
LSI_K = 100
BM25_K1 = 1.2
BM25_B = 0.75
JELINEK_MERCER_LAMBDA = 0.2

EXPECTED_DOCUMENTS = 1033
EXPECTED_QUERIES = 30
