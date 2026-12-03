from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from lifelines import CoxPHFitter

from analysis_groups import prepare_analysis_groups, GRADE_GROUPS

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "seer_breast_cancer_cleaned.csv"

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

@st.cache_data
def load_model_data(path):
    df = prepare_analysis_groups(pd.read_csv(path))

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
    model_df["race_other"] = df["Race"].str.startswith("Other").astype(int)

    is_distant = df["A Stage"] == "Distant"
    return model_df, is_distant

@st.cache_data
@st.cache_data
def fit_cox(model_df, stratify):
    cph = CoxPHFitter()
    if stratify:
        cph.fit(model_df, duration_col="months", event_col="event", strata=["hormone_negative"])
    else:
        cph.fit(model_df, duration_col="months", event_col="event")
    results = cph.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]]
    results.columns = ["Hazard ratio", "Lower 95%", "Upper 95%", "p-value"]
    results.index = [LABELS[name] for name in results.index]
    return results

def format_p(p):
    if p < 0.001:
        return "<0.001"
    return f"{p:.3f}"

def forest_plot(results):
    data = results.sort_values("Hazard ratio")
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=data["Hazard ratio"],
        y=data.index,
        mode="markers",
        marker=dict(size=10, color="#277DA8"),
        error_x=dict(
            type="data",
            symmetric=False,
            array=data["Upper 95%"] - data["Hazard ratio"],
            arrayminus=data["Hazard ratio"] - data["Lower 95%"],
        ),
        hovertemplate="%{y}<br>Hazard ratio: %{x:.2f}<extra></extra>",
    ))
    fig.add_vline(x=1, line_dash="dash", line_color="grey")
    fig.update_layout(
                xaxis=dict(
            title="Hazard ratio (log scale, 1 = same risk as the comparison group)",
            type="log",
            tickvals=[0.5, 0.75, 1, 1.5, 2, 3, 4],
        ),
        height=450,
        margin=dict(l=10, r=20, t=20, b=60),
    )
    return fig

st.title("Factors Together")
st.write(
    "The other pages look at one factor at a time. This page uses a Cox model "
    "to look at all factors together and shows how much each one changes the risk of death."
)

model_df, is_distant = load_model_data(DATA_PATH)

st.subheader("Model options")
left, right = st.columns(2)
stratify = left.checkbox("Split the model by hormone status")
remove_distant = right.checkbox("Remove the 92 Distant patients")

if remove_distant:
    model_df = model_df[~is_distant]

results = fit_cox(model_df, stratify)

col1, col2 = st.columns(2)
col1.metric("Patients in model", f"{len(model_df):,}")
col2.metric("Deaths", f"{model_df['event'].sum():,}")

st.subheader("Hazard Ratios")
st.plotly_chart(forest_plot(results), width="stretch")
table = results.round(2)
table["p-value"] = results["p-value"].apply(format_p)
st.dataframe(table, height=(len(table) + 1) * 35 + 3)

with st.expander("How to read this"):
    st.write(
        "A hazard ratio compares the risk of death in one group to a comparison group "
        "(shown in brackets). 1 means the same risk, 2 means about double, and below 1 means lower risk. "
        "Each dot is a hazard ratio and each line is its 95% range. If the line does not cross 1, "
        "the difference is unlikely to be chance."
    )
    st.write(
        "Hormone status breaks one of the Cox model's rules: its extra risk is concentrated in the "
        "first few years instead of staying the same over time. Splitting the model by hormone status "
        "fixes this. The hormone row then disappears, because the model no longer estimates it."
    )

st.subheader("Key Findings")
st.markdown(
    "- **Lymph nodes matter most.** N3 patients have about 3.2 times the risk of death of N1 patients.\n"
    "- **Hormone-negative patients** have about 2.9 times the risk, mostly in the first few years.\n"
    "- **Tumor size, grade and age also matter.** T4 has about 2.7 times the risk of T1, Grade III–IV about 2.3 times Grade I, "
    "and each 10 years of age about 1.24 times.\n"
    "- **The results are stable.** Try both options above: the main hazard ratios barely change."
)
st.caption(
    "Outcome is death from any cause, not only breast cancer. Data covers Stage II–III patients aged 30–69. "
    "These are patterns in this dataset, not proof of cause."
)
