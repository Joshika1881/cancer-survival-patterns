"""Basic course-project tests. Run: python -m unittest discover -s tests -v"""
from pathlib import Path
import sys
import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from analysis_groups import prepare_analysis_groups
from cox_analysis import CoxAnalysis


class ProjectTests(unittest.TestCase):
    def open_page(self, filename):
        app = AppTest.from_file(str(ROOT / filename), default_timeout=30).run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        return app

    def test_dataset(self):
        data = pd.read_csv(ROOT / "data/seer_breast_cancer_cleaned.csv")
        self.assertEqual(len(data), 4023)
        self.assertFalse(data.isna().any().any())
        self.assertEqual((data.Age.min(), data.Age.max()), (30, 69))

    def test_analysis_groups(self):
        data = pd.read_csv(ROOT / "data/seer_breast_cancer_cleaned.csv")
        grouped = prepare_analysis_groups(data)
        self.assertEqual(int(grouped["Death Event"].sum()), 616)
        self.assertEqual(set(grouped["Hormone Status"]), {"Positive", "Negative"})
        self.assertFalse(grouped["Age Group"].isna().any())

    def test_cox_race_encoding(self):
        data = pd.read_csv(
            ROOT / "data/seer_breast_cancer_cleaned.csv", nrows=3
        )
        data["Race"] = [
            "White", "Black",
            "Other (American Indian/AK Native, Asian/Pacific Islander)",
        ]
        model = CoxAnalysis(data).model_df
        indicators = model[["race_black", "race_other"]].values.tolist()
        self.assertEqual(indicators, [[0, 0], [1, 0], [0, 1]])

    def test_cox_rejects_unsupported_race(self):
        data = pd.read_csv(
            ROOT / "data/seer_breast_cancer_cleaned.csv", nrows=3
        )
        for label in ["Unknown", "", "   ", None, pd.NA, "Other unknown"]:
            with self.subTest(label=label):
                data.loc[1, "Race"] = label
                with self.assertRaisesRegex(ValueError, "Race"):
                    CoxAnalysis(data)

    def test_homepage(self):
        app = self.open_page("app.py")
        metrics = {metric.label: metric.value for metric in app.metric}
        self.assertEqual(metrics["Patients"], "4,023")
        self.assertEqual(metrics["Age Range"], "30–69")

    def test_analysis_pages_open(self):
        for page in sorted((ROOT / "pages").glob("*.py")):
            with self.subTest(page=page.name):
                app = self.open_page(page)
                self.assertTrue(len(app.title) > 0)
                self.assertTrue(len(app.dataframe) + len(app.get("plotly_chart")) > 0)

    def test_hormone_age_filter_and_table(self):
        app = self.open_page("pages/3_Hormone_&_Demographics.py")
        app.slider[0].set_range(50, 59)
        app.checkbox[0].check().run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(int(app.dataframe[0].value["Total patients"].sum()), 1390)
        app.selectbox[0].select("Race").run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(int(app.dataframe[0].value["Total patients"].sum()), 1390)


if __name__ == "__main__":
    unittest.main(verbosity=2)
