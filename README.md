# FICZON INC.
## AI-Powered Lead Intelligence & Sales Effectiveness

**Transforming Sales Data into Smarter Business Decisions with Machine Learning.**

[![LIVE DEMO](https://img.shields.io/badge/🚀_LIVE_DEMO-Explore_Application-FF4B4B?style=for-the-badge)](https://ficleadscoring.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/Machine_Learning-Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Streamlit](https://img.shields.io/badge/Web_App-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![GitHub](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/4kayasitayashu/fic-lead-scoring)

---

## 01 | PROJECT OVERVIEW

FicZon Inc. is facing challenges related to declining sales effectiveness and the manual categorization of incoming leads.

This project presents a Machine Learning-based solution designed to analyze historical sales lead information and predict whether a lead belongs to the **High Potential** or **Low Potential** category.

By transforming historical lead data into predictive insights, the solution aims to help sales teams prioritize promising opportunities, improve follow-up strategies, and make more informed business decisions.

### Project Highlights

- End-to-end Data Science workflow.
- Exploratory Data Analysis and business insights.
- Automated data preprocessing.
- Multiple Machine Learning model comparisons.
- Lead category prediction.
- Interactive Streamlit dashboard.
- Cloud deployment with Streamlit Community Cloud.

---

## 02 | LIVE APPLICATION

### Explore the Interactive Lead Intelligence Dashboard

[![Launch Streamlit Application](https://img.shields.io/badge/OPEN_LIVE_APPLICATION-CLICK_HERE-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ficleadscoring.streamlit.app/)

**Live Application:** https://ficleadscoring.streamlit.app/

The application provides four main sections:

| Application Module | Description |
|---|---|
| Dashboard Overview | Explore lead distribution and project statistics. |
| Lead Prediction | Predict lead potential using user-provided attributes. |
| Model Performance | Compare trained Machine Learning models. |
| About Project | Understand the business problem and methodology. |

---

## 03 | BUSINESS PROBLEM

FicZon Inc. receives leads through different sources, including digital channels and website enquiries.

Manually evaluating and categorizing every lead can be time-consuming. It may also result in promising opportunities being overlooked.

### Challenges and Proposed Solutions

| Business Challenge | Proposed Solution |
|---|---|
| Manual lead categorization | Automated Machine Learning classification |
| Difficulty identifying promising leads | High Potential / Low Potential prediction |
| Time spent pursuing low-quality leads | Data-driven lead prioritization |
| Limited visibility into lead patterns | Exploratory Data Analysis |
| Inconsistent lead evaluation | Standardized predictive workflow |

**Business Objective:** Develop a predictive solution that supports sales teams in identifying and prioritizing potential business opportunities.

---

## 04 | DATASET OVERVIEW

The original dataset contains 7,422 records and 9 columns.

### Dataset Statistics

| Metric | Value |
|---|---:|
| Total Records | 7,422 |
| Original Features | 9 |
| Records Used for Modeling | 7,340 |
| High Potential Leads | 2,849 |
| Low Potential Leads | 4,491 |
| Excluded Open Status Records | 82 |

### Original Dataset Features

- Created
- Product_ID
- Source
- Mobile
- EMAIL
- Sales_Agent
- Location
- Delivery_Mode
- Status

Customer mobile numbers and email addresses were excluded from the predictive feature set.

**Data Privacy:** The original customer dataset and database credentials are not included in this public repository.

---

## 05 | DATA CLEANING & FEATURE ENGINEERING

The following data preparation steps were performed:

- Identified missing and invalid values.
- Replaced blank strings and invalid entries with missing values.
- Converted the Created column into datetime format.
- Extracted year, month, day, and hour features.
- Analyzed lead status distribution.
- Created a binary lead category target.
- Excluded records with an unresolved Open status.
- Prepared categorical and numerical features for model training.

### Features Used for Prediction

| Feature Type | Features |
|---|---|
| Categorical | Product_ID, Source, Sales_Agent, Location, Delivery_Mode |
| Numerical | Created_Year, Created_Month, Created_Day, Created_Hour |

### Target Classification

The original lead statuses were mapped into two categories.

| High Potential | Low Potential |
|---|---|
| Potential | Junk Lead |
| In Progress Positive | Not Responding |
| Long Term | Just Enquiry |
| CONVERTED | In Progress Negative |
| converted | LOST |

**Important:** This target mapping is an analytical assumption made for this project. It is not an officially supplied target label.

The Open category was excluded because its potential could not be confidently determined.

---

## 06 | EXPLORATORY DATA ANALYSIS

Exploratory Data Analysis was performed to understand lead characteristics and discover patterns in sales performance.

### Key Analytical Areas

- Lead status distribution.
- Lead source analysis.
- Sales agent performance.
- Conversion rate analysis.
- Missing value analysis.
- Date and time patterns.
- High Potential vs. Low Potential distribution.

### Key Business Findings

| Observation | Insight |
|---|---|
| Most frequent lead status | Junk Lead |
| Leading lead source by volume | Call |
| Highest lead volume by agent | Sales-Agent-4 |
| Overall conversion rate | Approximately 11.48% |

Conversion rates varied across lead sources and sales agents, indicating opportunities for more targeted sales strategies.

---

## 07 | MACHINE LEARNING WORKFLOW

The project follows a structured end-to-end Machine Learning pipeline.

```text
                 HISTORICAL SALES DATA
                           |
                           v
                 DATA CLEANING
                           |
                           v
              EXPLORATORY DATA ANALYSIS
                           |
                           v
                 FEATURE ENGINEERING
                           |
                           v
                TARGET CLASSIFICATION
                           |
                           v
                 TRAIN-TEST SPLIT
                      80 : 20
                           |
                           v
                 DATA PREPROCESSING
                           |
                           v
              MACHINE LEARNING MODELS
                           |
             +-------------+-------------+
             |             |             |
             v             v             v
          Logistic      Random       Balanced
         Regression     Forest      Logistic Reg.
             |             |             |
             +-------------+-------------+
                           |
                           v
                   MODEL EVALUATION
                           |
                           v
                  SELECTED MODEL
                           |
                           v
                 STREAMLIT WEB APP
                           |
                           v
                  LEAD PREDICTION
```

### Data Preprocessing Pipeline

**Categorical Features**
- Most Frequent Imputation.
- One-Hot Encoding.
- Unknown category handling.

**Numerical Features**
- Median Imputation.
- Standard Scaling.

The preprocessing operations were integrated into Scikit-learn pipelines to ensure consistent transformations during training and prediction.

---

## 08 | MODEL PERFORMANCE

Three Machine Learning models were trained and evaluated using a stratified 80:20 train-test split.

### Performance Comparison

| Model | Accuracy | High Potential Recall | High Potential F1 |
|---|---:|---:|---:|
| Logistic Regression | 72.48% | 55% | 61% |
| Random Forest | 71.87% | 56% | 61% |
| Balanced Logistic Regression | 70.57% | **73%** | **66%** |

### Selected Model: Balanced Logistic Regression

The Balanced Logistic Regression model was selected as the preferred candidate.

**Reason for Selection**

Accuracy alone does not fully represent the project's business objective.

Identifying promising leads is particularly important. The balanced model achieved **73% recall for High Potential leads**, compared with 55% and 56% for the other models.

This means it identifies a larger proportion of actual High Potential leads, although it also introduces more false-positive predictions.

The model was therefore selected based on the project's priority of reducing missed sales opportunities.

---

## 09 | TECHNOLOGY STACK

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Database | MySQL |
| Database Connectivity | SQLAlchemy, PyMySQL |
| Model Persistence | Joblib |
| Development Environment | Jupyter Notebook, VS Code |
| Web Application | Streamlit |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## 10 | PROJECT STRUCTURE

```text
fic-lead-scoring/
│
├── app.py
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── notebooks/
│   └── Sales_Effectiveness_Lead_Prediction.ipynb
│
└── models/
    ├── best_lead_prediction_model.pkl
    └── model_comparison.csv
```

---

## 11 | RUN THE PROJECT LOCALLY

Follow these instructions to run the application on your local machine.

### Prerequisites

- Python 3.10 or higher.
- Git installed.
- VS Code (recommended).

### Step 1 — Clone the Repository

```bash
git clone https://github.com/4kayasitayashu/fic-lead-scoring.git
```

### Step 2 — Navigate to the Project Folder

```bash
cd fic-lead-scoring
```

### Step 3 — Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4 — Activate the Virtual Environment

For Windows CMD:

```bash
.venv\Scripts\activate.bat
```

### Step 5 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6 — Launch the Streamlit Application

```bash
streamlit run app.py
```

### Local Application URL

```text
http://localhost:8501
```

The application will automatically open in your default browser.

---

## 12 | STREAMLIT CLOUD DEPLOYMENT

The application is deployed using Streamlit Community Cloud and connected to the GitHub repository.

### Deployment Configuration

| Configuration | Value |
|---|---|
| Deployment Platform | Streamlit Community Cloud |
| GitHub Repository | 4kayasitayashu/fic-lead-scoring |
| Branch | main |
| Main File | app.py |
| Dependencies | requirements.txt |
| Model File | models/best_lead_prediction_model.pkl |

### Access the Deployed Application

[**Launch FicZon Lead Intelligence Application ↗**](https://ficleadscoring.streamlit.app/)

---

## 13 | BUSINESS RECOMMENDATIONS

Based on the analytical findings, the following recommendations can support sales effectiveness:

1. Prioritize High Potential leads for timely follow-ups.
2. Analyze lead source performance to guide marketing and acquisition strategies.
3. Monitor sales agent conversion rates alongside total lead volume.
4. Review Low Potential predictions before automatically discarding leads.
5. Periodically retrain and evaluate the model using updated sales data.

---

## 14 | LIMITATIONS & FUTURE SCOPE

### Current Limitations

- Target labels are based on an assumed mapping of original lead statuses.
- The Open category was excluded from model training.
- Model evaluation was performed using a train-test split.
- Predicted probabilities are estimates, not guaranteed conversion probabilities.
- Performance may change when new lead data differs from the training data.
- The model has not yet been validated as a production-grade sales system.

### Future Enhancements

- Real-time CRM integration.
- Automated model retraining.
- Advanced lead scoring and prioritization.
- Model drift monitoring.
- Explainable AI using SHAP.
- Advanced sales performance analytics.
- Continuous model evaluation.

---

## 15 | PROJECT DELIVERABLES

| Deliverable | Status |
|---|---|
| Data Cleaning & Preprocessing | Completed |
| Exploratory Data Analysis | Completed |
| Feature Engineering | Completed |
| Machine Learning Model Training | Completed |
| Model Comparison | Completed |
| Model Saving & Loading | Completed |
| Interactive Streamlit Application | Deployed |
| Project Documentation | Included |

---

## 16 | PROJECT LINKS

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/4kayasitayashu/fic-lead-scoring) |
| Live Streamlit Application | [Open Live Demo](https://ficleadscoring.streamlit.app/) |

---

## FINAL THOUGHT

This project demonstrates an end-to-end Data Science workflow, from raw data preparation and exploratory analysis to Machine Learning model development, evaluation, and interactive deployment.

**The goal is not just to predict leads, but to turn sales data into smarter decisions.**

---

**Built with Python | Machine Learning | Scikit-learn | Streamlit**

⭐ If you find this project interesting, consider giving the repository a star!