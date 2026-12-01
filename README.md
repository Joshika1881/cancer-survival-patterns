
# Cancer Survival Patterns

## 1. Abstract / Overview

Cancer Survival Patterns is an interactive web application designed to explore breast cancer survival outcomes across different demographic and clinical characteristics. The application examines how cancer stage, tumor grade, age, hormone receptor status, and other patient characteristics are associated with survival.

The project's primary objective is to identify and communicate survival patterns rather than predict individual patient outcomes. Through interactive visualizations and statistical analyses, users can explore differences between patient groups and better understand the factors associated with survival.

The application is intended for healthcare researchers, public health professionals, students, and individuals interested in cancer survival research. It provides an accessible interface for exploring complex healthcare data without requiring advanced programming or statistical knowledge.

The exploratory analysis found that approximately 15.3% of patients in the cleaned dataset had a recorded death event. The application allows users to investigate how survival outcomes vary across demographic and clinical groups and examine multiple characteristics together.

## 2. Data Description

This project uses the SEER Breast Cancer dataset obtained through IEEE DataPort. The dataset is derived from the Surveillance, Epidemiology, and End Results (SEER) program, which collects cancer-related information to support research and public health surveillance.

The original dataset contained 4,024 records and 16 columns. Following data cleaning, the working dataset contained 4,023 records and 15 columns, with no remaining missing values or duplicate records identified.

### Dataset Variables

| Variable | Description |
|---|---|
| Age | Patient age |
| Race | Recorded racial category |
| Marital Status | Patient marital status |
| T Stage | Classification of the primary tumor |
| N Stage | Classification of regional lymph node involvement |
| 6th Stage | Overall cancer stage classification |
| Grade | Histological tumor grade |
| A Stage | Extent of cancer spread |
| Tumor Size | Recorded tumor size |
| Estrogen Status | Estrogen receptor status |
| Progesterone Status | Progesterone receptor status |
| Regional Node Examined | Number of regional lymph nodes examined |
| Regional Node Positive | Number of regional lymph nodes positive for cancer |
| Survival Months | Recorded survival or follow-up duration in months |
| Status | Recorded vital status (Alive or Dead) |

### Data Cleaning and Preparation

The data preparation process included:

- Removing an unnecessary empty column.
- Correcting inconsistent column names.
- Removing unnecessary whitespace from categorical values.
- Checking for missing values and duplicate records.
- Reviewing categorical and numerical variables for consistency.
- Creating standardized age, stage, grade, and hormone receptor groups for analysis.
- Creating a binary event indicator for survival analysis.

The cleaned dataset is stored in `data/seer_breast_cancer_cleaned.csv` and serves as the primary data source for the application.

The dataset includes patients between 30 and 69 years old and cancer stages IIA through IIIC. These characteristics limit the generalizability of the findings to other breast cancer populations.

## 3. Algorithm Description

The application combines descriptive statistics, exploratory data analysis, and survival analysis methods to examine breast cancer survival patterns.

### Exploratory Data Analysis

Exploratory data analysis (EDA) is used to summarize patient characteristics and examine distributions across demographic and clinical variables. Pandas is used to filter, group, aggregate, and transform the dataset.

Interactive visualizations allow users to compare characteristics such as age, cancer stage, tumor grade, race, marital status, and hormone receptor status.

### Kaplan-Meier Survival Analysis

The Kaplan-Meier estimator is used to estimate survival probabilities over time while accounting for censored observations.

Patients recorded as deceased are treated as observed events, while patients recorded as alive at the end of their observed follow-up are treated as right-censored.

Survival curves allow users to compare survival patterns between patient groups. Estimated survival probabilities at specific time points, such as five years, provide additional context for interpreting outcomes.

### Group Comparisons

Patients are organized into standardized demographic and clinical groups to support consistent comparisons throughout the application.

These comparisons help users explore differences in survival patterns and hormone receptor distributions across patient characteristics.

### Cox Proportional Hazards Model

The Cox proportional hazards model examines associations between multiple patient characteristics and the hazard of death simultaneously.

Unlike individual group comparisons, the Cox model allows several explanatory variables to be considered together. Hazard ratios help communicate the direction and relative strength of these associations.

A hazard ratio greater than 1 indicates a higher estimated hazard relative to the reference group, while a hazard ratio below 1 indicates a lower estimated hazard.

The model is intended to support exploratory interpretation rather than clinical prediction. Statistical associations should not be interpreted as evidence of causation.

## 4. Tools Used

| Tool | Purpose |
|---|---|
| Python | Primary programming language for data processing, statistical analysis, and application development |
| Pandas | Data cleaning, transformation, filtering, aggregation, and manipulation |
| Streamlit | Development of the interactive web application and user interface |
| Plotly | Creation of interactive charts and data visualizations |
| Matplotlib | Creation of statistical plots and supporting visualizations |
| Lifelines | Implementation of survival analysis methods, including Kaplan-Meier estimation and Cox regression |
| Jupyter Notebook | Exploratory data analysis, data preparation, and statistical experimentation |
| Git | Version control and tracking code changes |
| GitHub | Repository hosting, collaboration, branch management, and integration of team contributions |
| Visual Studio Code | Code development, editing, and debugging |

These tools support a collaborative and reproducible workflow, from data preparation and analysis to application development and visualization.

## 5. Ethical Concerns

### Patient Privacy

Healthcare data contains sensitive information that must be handled responsibly. The application uses an existing research dataset rather than collecting personal health information directly from users.

The project avoids displaying personally identifying patient information and primarily communicates findings through aggregated statistics and visualizations.

### Representation and Demographic Bias

The dataset represents a specific breast cancer population and may not adequately represent all age groups, racial groups, cancer stages, or socioeconomic backgrounds.

Differences in sample sizes across demographic categories may influence the reliability of comparisons. Small patient groups should be interpreted cautiously, and findings should not be generalized beyond the population represented in the dataset.

### Association Versus Causation

Observed relationships between patient characteristics and survival do not establish that those characteristics directly cause differences in survival.

Factors not included in the dataset, such as treatment accessibility, socioeconomic conditions, comorbidities, and healthcare quality, may influence outcomes.

The application communicates results as statistical associations rather than causal conclusions.

### Responsible Interpretation

Survival probabilities and hazard ratios may be misunderstood as predictions of an individual patient's life expectancy.

To mitigate this risk, the application focuses on population-level patterns and provides explanations to help users interpret statistical results. The application is intended for educational and exploratory purposes and should not replace professional medical advice or clinical decision-making.

### Transparency and Reproducibility

The project maintains its source code, data preparation notebooks, and analysis methods in a shared GitHub repository.

Documenting the dataset, analytical methods, assumptions, and limitations helps users understand how findings were generated and supports reproducibility.

Sensitive configuration information should remain outside the public repository. Local environment files are excluded through `.gitignore`.

## Application Features

### Data Overview

Provides a general summary of the cleaned breast cancer dataset, including patient characteristics, data distributions, and descriptive statistics.

### Stage Survival

Explores survival patterns across cancer stages using survival curves and group-level comparisons.

### Hormone & Demographics

Examines estrogen and progesterone receptor status across demographic and clinical groups, including age, race, marital status, and tumor grade.

### Factors Together

Examines how multiple patient characteristics are associated with survival through Cox proportional hazards regression.

## Repository Structure

    cancer-survival-patterns/
    ├── .streamlit/
    ├── data/
    │   ├── seer_breast_cancer.csv
    │   └── seer_breast_cancer_cleaned.csv
    ├── notebooks/
    ├── pages/
    ├── .gitignore
    ├── analysis_groups.py
    ├── app.py
    ├── requirements.txt
    └── README.md

- `data/`: Original and cleaned datasets.
- `notebooks/`: Data cleaning, exploratory analysis, and statistical development.
- `pages/`: Individual pages of the Streamlit application.
- `.streamlit/`: Streamlit application configuration.
- `analysis_groups.py`: Shared data preparation and grouping functions.
- `app.py`: Main entry point for the Streamlit application.
- `requirements.txt`: Required Python dependencies.
- `.gitignore`: Excludes local environments, sensitive configuration files, and unnecessary generated files.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Joshika1881/cancer-survival-patterns.git
cd cancer-survival-patterns
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

### 5. Explore the application

Open the local URL displayed in the terminal and use the sidebar to navigate between the available analysis pages. Interactive controls and visualizations allow users to explore different patient groups and survival patterns.

## Project Limitations

- The dataset includes a limited range of patient ages and cancer stages.
- Some demographic and clinical groups may have smaller sample sizes than others.
- Important variables, including detailed treatment information and socioeconomic characteristics, may not be available.
- Survival estimates depend on the available follow-up information.
- Statistical models rely on assumptions that may affect their interpretation.
- Findings describe associations within the available dataset and should not be used for individual medical predictions.

## Contributors

- Joshika Sathyamathan
- Sai Charan Pamidi
- Han Zi

## Course Information

DSCI-D 501: Introduction to Data Science Programming

Indiana University Indianapolis

Fall 2026

## Data Sources and References

- IEEE DataPort: SEER Breast Cancer Dataset.
- National Cancer Institute, Surveillance, Epidemiology, and End Results (SEER) Program: https://seer.cancer.gov/
- Lifelines Documentation: https://lifelines.readthedocs.io/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Streamlit Documentation: https://docs.streamlit.io/
- Plotly Python Documentation: https://plotly.com/python/

## Disclaimer

This application was developed for academic and educational purposes. It is not intended to provide medical advice, clinical recommendations, diagnoses, or individualized survival predictions.
