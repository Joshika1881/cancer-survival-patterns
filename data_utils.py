import pandas as pd
from config import DATA_PATH


def load_data():
    """Load the cleaned breast cancer dataset."""
    return pd.read_csv(DATA_PATH)


def get_patient_count(df):
    """Return the total number of patient records."""
    return len(df)


def get_age_range(df):
    """Return the minimum and maximum patient ages."""
    return int(df["Age"].min()), int(df["Age"].max())


def get_stage_range(df):
    """Return the first and last represented cancer stages."""
    stage_order = ["I", "IA", "IB", "II", "IIA", "IIB",
                   "III", "IIIA", "IIIB", "IIIC", "IV"]

    stages = df["6th Stage"].dropna().unique()
    available = [stage for stage in stage_order if stage in stages]

    return available[0], available[-1]
