import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from config import DATA_PATH
from cox_analysis import CoxAnalysis

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

@st.cache_data
def run_cox(data, stratify, remove_distant):
    analysis = CoxAnalysis(data).fit(stratify=stratify, remove_distant=remove_distant)
    return analysis.results(), analysis.n_patients, analysis.n_deaths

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

try:
    data = load_data(DATA_PATH)
except FileNotFoundError:
    st.error(f"Data file not found at {DATA_PATH}. Check DATA_PATH in your .env file.")
    st.stop()

st.subheader("Model options")
left, right = st.columns(2)
stratify = left.checkbox("Split the model by hormone status")
remove_distant = right.checkbox("Remove the 92 Distant patients")

try:
    results, n_patients, n_deaths = run_cox(data, stratify, remove_distant)
except (ValueError, RuntimeError) as error:
    st.error(str(error))
    st.stop()

col1, col2 = st.columns(2)
col1.metric("Patients in model", f"{n_patients:,}")
col2.metric("Deaths", f"{n_deaths:,}")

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
