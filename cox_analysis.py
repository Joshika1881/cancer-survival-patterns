"""Cox model for the Factors Together page."""
import pandas as pd
from lifelines import CoxPHFitter
from lifelines.exceptions import ConvergenceError

from analysis_groups import prepare_analysis_groups, GRADE_GROUPS

REQUIRED_COLUMNS = [
    "Age", "Race", "T Stage", "N Stage", "6th Stage", "Grade", "A Stage",
    "Estrogen Status", "Progesterone Status", "Survival Months", "Status",
]

OTHER_RACE = "Other (American Indian/AK Native, Asian/Pacific Islander)"
VALID_RACES = ("White", "Black", OTHER_RACE)

LABELS = {
    "age_per_10_years": "Age (per 10 years)",
    "T2": "Tumor T2 (vs T1)",
    "T3": "Tumor T3 (vs T1)",
    "T4": "Tumor T4 (vs T1)",
    "N2": "Lymph nodes N2 (vs N1)",
    "N3": "Lymph nodes N3 (vs N1)",
    "grade_II": "Grade II (vs I)",
    "grade_III_IV": "Grade III–IV (vs I)",
    "hormone_negative": "Hormone negative (vs positive)",
    "race_black": "Race: Black (vs White)",
    "race_other": "Race: Other (vs White)",
}


class CoxAnalysis:
    """Prepare the patient data, fit a Cox model and return its hazard ratios.

    Example: CoxAnalysis(data).fit(stratify=True).results()
    """

    def __init__(self, data):
        """Check the required columns and prepare the data for the model."""
        missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
        if missing:
            raise ValueError(f"The dataset is missing required columns: {', '.join(missing)}")

        # Only White should have zero for both race indicators.
        invalid_race = ~data["Race"].isin(VALID_RACES)
        if invalid_race.any():
            raise ValueError(
                f"Missing or unsupported Race values in {invalid_race.sum()} "
                "record(s). Check the Race column against the dataset's "
                "documented categories before fitting the Cox model."
            )

        self.data = prepare_analysis_groups(data)
        self.model_df = self._build_model_columns()
        self.is_distant = self.data["A Stage"] == "Distant"
        self.model = None
        self.n_patients = 0
        self.n_deaths = 0

    def _build_model_columns(self):
        """Turn the patient data into the numeric columns the Cox model needs."""
        df = self.data

        model_df = pd.DataFrame()
        model_df["months"] = df["Survival Months"]
        model_df["event"] = df["Death Event"].astype(int)
        model_df["age_per_10_years"] = df["Age"] / 10

        model_df["T2"] = (df["T Stage"] == "T2").astype(int)
        model_df["T3"] = (df["T Stage"] == "T3").astype(int)
        model_df["T4"] = (df["T Stage"] == "T4").astype(int)

        model_df["N2"] = (df["N Stage"] == "N2").astype(int)
        model_df["N3"] = (df["N Stage"] == "N3").astype(int)

        model_df["grade_II"] = (df["Grade Group"] == GRADE_GROUPS[1]).astype(int)
        model_df["grade_III_IV"] = (df["Grade Group"] == GRADE_GROUPS[2]).astype(int)

        model_df["hormone_negative"] = (df["Hormone Status"] == "Negative").astype(int)

        model_df["race_black"] = (df["Race"] == "Black").astype(int)
        model_df["race_other"] = (df["Race"] == OTHER_RACE).astype(int)

        return model_df

    def fit(self, stratify=False, remove_distant=False):
        """Fit the Cox model with the chosen options and return self."""
        model_df = self.model_df
        if remove_distant:
            model_df = model_df[~self.is_distant]

        self.n_patients = len(model_df)
        self.n_deaths = int(model_df["event"].sum())

        cph = CoxPHFitter()
        try:
            if stratify:
                cph.fit(model_df, duration_col="months", event_col="event", strata=["hormone_negative"])
            else:
                cph.fit(model_df, duration_col="months", event_col="event")
        except (ConvergenceError, ValueError) as error:
            raise RuntimeError(f"The Cox model could not be fitted: {error}") from error

        self.model = cph
        return self

    def results(self):
        """Return the table of hazard ratios, 95% ranges and p-values."""
        if self.model is None:
            raise RuntimeError("Call fit() before results().")

        results = self.model.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]]
        results.columns = ["Hazard ratio", "Lower 95%", "Upper 95%", "p-value"]
        results.index = [LABELS[name] for name in results.index]
        return results
