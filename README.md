# Cancer Survival Patterns

## Live Application

[Launch Cancer Survival Patterns App](https://cancer-survival-patterns.streamlit.app)

## 1. Abstract / Overview

Cancer Survival Patterns is an interactive Streamlit web application designed to explore breast cancer survival outcomes across demographic and clinical characteristics. The application examines how age, cancer stage, tumor grade, hormone receptor status, and other patient characteristics are associated with survival.

The primary objective is to identify survival patterns rather than predict individual patient outcomes. The intended stakeholders include healthcare researchers, public health professionals, and students interested in cancer survival research.

The final dataset contains 4,023 patient records, with approximately 15.3% having a recorded death event. Interactive visualizations and statistical analyses help users understand differences in survival across patient groups and examine multiple associated factors.

## 2. Data Description

This project uses the SEER Breast Cancer dataset obtained through IEEE DataPort. The dataset is derived from the Surveillance, Epidemiology, and End Results (SEER) program.

The original dataset contained 4,024 records and 16 columns. After initial cleaning, the dataset contained 4,023 records and 15 columns. Five additional variables were created to support statistical analysis.

The final working dataset contains **4,023 records and 20 variables**.

### Cleaned Variables

| Variable | Description |
|---|---|
| Age | Patient age |
| Race | Recorded racial category |
| Marital Status | Patient marital status |
| T Stage | Primary tumor classification |
| N Stage | Regional lymph node involvement |
| 6th Stage | Overall cancer stage |
| Grade | Histological tumor grade |
| A Stage | Extent of cancer spread |
| Tumor Size | Recorded tumor size |
| Estrogen Status | Estrogen receptor status |
| Progesterone Status | Progesterone receptor status |
| Regional Node Examined | Number of lymph nodes examined |
| Regional Node Positive | Number of positive lymph nodes |
| Survival Months | Recorded survival or follow-up duration |
| Status | Recorded vital status |

### Derived Variables

| Variable | Description |
|---|---|
| Death | Binary event indicator for survival analysis |
| Age Group | Categorized patient ages |
| Hormone Status | Combined hormone receptor status |
| Grade Group | Standardized tumor grade categories |
| Stage Group | Standardized cancer stage categories |

### Data Cleaning

- Removed an unnecessary empty column.
- Corrected inconsistent column names.
- Removed unnecessary whitespace from categorical values.
- Checked for missing values and duplicate records.
- Created five derived variables.
- Standardized group definitions across application pages.

The cleaned dataset is stored in `data/seer_breast_cancer_cleaned.csv`.

The dataset includes patients aged 30–69 and cancer stages IIA–IIIC.

## 3. Algorithm Description

### Exploratory Data Analysis

Pandas is used to filter, group, aggregate, and transform the dataset. Descriptive statistics and interactive visualizations summarize demographic and clinical characteristics.

### Kaplan-Meier Survival Analysis

The Kaplan-Meier estimator estimates survival probabilities over time while accounting for censored observations. Patients recorded as deceased are treated as observed events, while patients recorded as alive are treated as right-censored.

Survival curves allow users to compare survival patterns across patient groups.

### Group Comparisons

Patients are organized into standardized age, stage, grade, and hormone receptor groups. These comparisons help users explore differences in survival patterns across demographic and clinical characteristics.

### Cox Proportional Hazards Model

The Cox proportional hazards model examines associations between multiple patient characteristics and the hazard of death simultaneously.

Hazard ratios above 1 indicate a higher estimated hazard relative to the reference group, while hazard ratios below 1 indicate a lower estimated hazard.

The model is intended for exploratory analysis rather than individual clinical prediction.

### Reusable Python Functions

The `data_utils.py` module contains four reusable functions:

| Function | Purpose |
|---|---|
| `load_data()` | Loads the cleaned dataset |
| `get_patient_count(df)` | Calculates the number of patient records |
| `get_age_range(df)` | Calculates minimum and maximum patient ages |
| `get_stage_range(df)` | Identifies the range of cancer stages |

All four functions are imported and called directly in `app.py` to dynamically calculate homepage statistics.

The `analysis_groups.py` module provides shared data preparation and grouping functionality.

## 4. Tools Used

| Tool | Purpose |
|---|---|
| Python | Application development and statistical analysis |
| Pandas | Data cleaning and manipulation |
| Streamlit | Interactive web application development |
| Plotly | Interactive data visualizations |
| Matplotlib | Statistical plots |
| Lifelines | Kaplan-Meier analysis and Cox regression |
| Jupyter Notebook | Data preparation and exploratory analysis |
| python-dotenv | Environment variable configuration |
| os | Accessing environment variables |
| pathlib | File path management |
| Git | Version control |
| GitHub | Repository hosting and team collaboration |
| Visual Studio Code | Code development and debugging |

## 5. Ethical Concerns

### Patient Privacy

The application uses an existing research dataset rather than collecting personal health information directly from users. Results primarily focus on aggregated statistics and visualizations to reduce privacy risks.

### Representation and Demographic Bias

The dataset represents a limited breast cancer population. Certain age groups, racial groups, and cancer stages may be underrepresented. Small sample sizes may also affect the reliability of comparisons.

Results should be interpreted cautiously and should not be generalized to all breast cancer patients.

### Association Versus Causation

Statistical associations do not establish causation. Factors such as treatment accessibility, socioeconomic conditions, comorbidities, and healthcare quality may influence survival outcomes but are not fully represented in the dataset.

### Responsible Interpretation

Survival probabilities and hazard ratios should not be interpreted as predictions of an individual patient's life expectancy.

The application is intended for educational and exploratory purposes and should not replace professional medical advice or clinical decision-making.

### Transparency and Reproducibility

The source code, data preparation notebooks, and analytical methods are maintained in a shared GitHub repository.

Documenting the dataset, methods, assumptions, and limitations supports reproducibility. Local environment configuration is excluded from the public repository through `.gitignore`.

## Application Features

### Data Overview

Provides an overall summary of the dataset, descriptive statistics, patient characteristics, and interactive visualizations.

### Stage Survival

Explores survival patterns across cancer stages using Kaplan-Meier survival curves and group comparisons.

### Hormone & Demographics

Provides receptor counts, age comparisons, and receptor proportions by race, marital status, and grade. This page adapts Han's exploratory data analysis notebook and includes grade comparisons using the cleaned dataset.

### Factors Together

Uses Cox proportional hazards regression to examine how multiple patient characteristics are associated with survival.

## Repository Structure

    cancer-survival-patterns/
    ├── .streamlit/
    ├── data/
    ├── notebooks/
    ├── pages/
    ├── tests/
    ├── testing/
    ├── .gitignore
    ├── analysis_groups.py
    ├── app.py
    ├── config.py
    ├── cox_analysis.py
    ├── data_utils.py
    ├── requirements.txt
    └── README.md

- `data/`: Original and cleaned datasets.
- `notebooks/`: Data cleaning and exploratory analysis.
- `pages/`: Individual Streamlit application pages.
- `tests/`: Automated project tests.
- `testing/`: Testing documentation and evidence.
- `analysis_groups.py`: Shared grouping functions.
- `app.py`: Main application entry point.
- `config.py`: Shared dataset path configuration.
- `cox_analysis.py`: Python class for Cox proportional hazards analysis.
- `data_utils.py`: Reusable data-loading and summary functions.
- `requirements.txt`: Required Python dependencies.
- `.gitignore`: Excludes local environment files and unnecessary generated files.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Joshika1881/cancer-survival-patterns.git
cd cancer-survival-patterns
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Environment Configuration

Create a local `.env` file in the project root containing:

```ini
DATA_PATH=data/seer_breast_cancer_cleaned.csv
```

The application uses `python-dotenv` and `config.py` to load the dataset path. All four analysis pages and the homepage data-loading module use this shared configuration.

If the environment variable is unavailable, the application uses the default dataset path.

The `.env` file is excluded from GitHub through `.gitignore` and should not be committed.

## Run the App

```bash
python -m streamlit run app.py
```

Use the sidebar to navigate between Data Overview, Stage Survival, Hormone & Demographics, and Factors Together.

## Project Limitations

- Limited patient age and cancer stage ranges.
- Unequal sample sizes across demographic groups.
- Limited treatment and socioeconomic information.
- Survival estimates depend on available follow-up information.
- Statistical associations do not establish causation.
- Results should not be used for individualized medical predictions.

## Contributors

- Joshika Sathyamathan
- Sai Charan Pamidi
- Han Zi

## Course Information

DSCI-D 501: Introduction to Data Science Programming

Indiana University Indianapolis

Fall 2026

## References

- IEEE DataPort: SEER Breast Cancer Dataset
- National Cancer Institute: https://seer.cancer.gov/
- Pandas: https://pandas.pydata.org/docs/
- Streamlit: https://docs.streamlit.io/
- Lifelines: https://lifelines.readthedocs.io/
- Plotly: https://plotly.com/python/
- python-dotenv: https://pypi.org/project/python-dotenv/

## Disclaimer

This application was developed for academic and educational purposes. It is not intended to provide medical advice, clinical recommendations, diagnoses, or individualized survival predictions.
