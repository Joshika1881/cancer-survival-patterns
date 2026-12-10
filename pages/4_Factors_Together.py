import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from lifelines import KaplanMeierFitter

from analysis_groups import prepare_analysis_groups
from config import DATA_PATH
from cox_analysis import CoxAnalysis

HORMONE_GROUPS = ["Positive", "Negative"]
HORMONE_COLORS = {"Positive": "#277DA8", "Negative": "#EF553B"}

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

@st.cache_data
def run_cox(data, stratify, remove_distant):
    analysis = CoxAnalysis(data).fit(stratify=stratify, remove_distant=remove_distant)
    return analysis.results(), analysis.n_patients, analysis.n_deaths

@st.cache_data
def hormone_over_time(data, remove_distant):
    """Kaplan-Meier curves and early-death numbers for each hormone status."""
    df = prepare_analysis_groups(data)
    if remove_distant:
        df = df[df["A Stage"] != "Distant"]

    curves = {}
    rows = {}
    for status in HORMONE_GROUPS:
        group = df[df["Hormone Status"] == status]
        if group.empty:
            raise ValueError(f"No hormone-{status.lower()} patients in the data.")
        months = group["Survival Months"]
        died = group["Death Event"].astype(int)

        kmf = KaplanMeierFitter().fit(months, died)
        curves[status] = kmf.survival_function_.iloc[:, 0]

        death_months = months[died == 1]
        n_deaths = len(death_months)
        rows[status] = {
            "Patients": len(group),
            "Deaths": n_deaths,
            "5-year survival": f"{kmf.survival_function_at_times(60).iloc[0]:.1%}",
            "Median month of death": f"{death_months.median():.0f}" if n_deaths else "–",
            "Deaths within 2 years": f"{(death_months <= 24).mean():.1%}" if n_deaths else "–",
        }

    table = pd.DataFrame.from_dict(rows, orient="index")
    table.index.name = "Hormone status"
    return curves, table

def hormone_curve_plot(curves):
    fig = go.Figure()
    for status, curve in curves.items():
        fig.add_trace(go.Scatter(
            x=curve.index,
            y=curve.values,
            name=f"Hormone {status.lower()}",
            line=dict(color=HORMONE_COLORS[status], width=2.5),
            line_shape="hv",
            hovertemplate=f"Hormone {status.lower()}<br>Month %{{x}}<br>%{{y:.1%}} alive<extra></extra>",
        ))
    fig.add_vline(x=60, line_dash="dot", line_color="grey", annotation_text="5 years")
    fig.update_layout(
        xaxis=dict(title="Months since diagnosis", tickmode="linear", tick0=0, dtick=12),
        yaxis=dict(title="Patients alive", tickformat=".0%", range=[0, 1]),
        height=450,
        legend=dict(title=None),
        margin=dict(l=60, r=20, t=40, b=60),
    )
    return fig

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
stratify = left.checkbox("Split the model by hormone status", value=True)
remove_distant = right.checkbox("Remove the 92 Distant patients")

if not stratify:
    st.warning(
        "Hormone status breaks the Cox model's proportional hazards assumption. Its extra risk is "
        "concentrated in the first two years, so the single hazard ratio for hormone status shown below "
        "is misleading. Tick \"Split the model by hormone status\" for reliable results."
    )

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
        "first few years instead of staying the same over time. That is why the model is split by "
        "hormone status by default. When it is split, the model does not estimate a hazard ratio for "
        "hormone status, so that row is not shown. The survival curves below show how hormone status "
        "affects survival over time instead."
    )

st.subheader("Hormone Status Over Time")
try:
    curves, hormone_table = hormone_over_time(data, remove_distant)
    st.plotly_chart(hormone_curve_plot(curves), width="stretch")
    st.dataframe(hormone_table)
    st.caption(
        "Hormone-negative patients die much earlier: the gap between the two lines opens in the first "
        "two years. This is why one hazard ratio for hormone status is misleading."
    )
except (ValueError, KeyError) as error:
    st.error(f"Could not show hormone status over time: {error}")

st.subheader("Key Findings")
st.markdown(
    "- **Lymph nodes matter most.** N3 patients have about 3.2 times the risk of death of N1 patients.\n"
    "- **Hormone-negative risk is concentrated early.** 48% of hormone-negative deaths happened in the "
    "first two years, compared with 17% for hormone-positive patients, and 5-year survival is about 61% "
    "vs. 90%. Because this effect changes over time, the model is split by hormone status instead of "
    "giving one number.\n"
    "- **Tumor size, grade and age also matter.** T4 has about 2.6 times the risk of T1, Grade III–IV "
    "about 2.3 times Grade I, and each 10 years of age about 1.24 times.\n"
    "- **The results are stable.** Try the options above: the main hazard ratios barely change."
)
st.caption(
    "Outcome is death from any cause, not only breast cancer. Data covers Stage II–III patients aged 30–69. "
    "These are patterns in this dataset, not proof of cause."
)
