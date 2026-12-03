import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

DATA_PATH = BASE_DIR / os.getenv(
    "DATA_PATH",
    "data/seer_breast_cancer_cleaned.csv"
)
