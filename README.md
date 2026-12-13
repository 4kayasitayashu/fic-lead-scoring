# ✦ FicZon Inc. | AI-Powered Lead Intelligence & Sales Effectiveness

\<p align="center">

\<strong>Transforming raw sales leads into actionable business intelligence using Machine Learning.\</strong>

\<br/>\<br/>

&#x20; \<a href="[https://ficleadscoring.streamlit.app/](https://ficleadscoring.streamlit.app/)">
&#x20;   \<strong>↗ LIVE DEMO — EXPLORE THE APPLICATION\</strong>
&#x20; \</a>

\<br/>\<br/>

&#x20; \<img src="[https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Machine%20Learning-Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-F7931E?style=for-the-badge\&logo=scikitlearn\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Interactive%20App-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Interactive%20App-Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Status-Deployed-success?style=for-the-badge](https://img.shields.io/badge/Status-Deployed-success?style=for-the-badge)" />

\</p>

---

## ◈ 01. Project Vision

**What if a sales team could identify its most promising leads before spending valuable time pursuing them?**

FicZon Inc. faces a business challenge involving declining sales effectiveness and the manual categorization of incoming leads.

This project introduces a Machine Learning-powered lead intelligence solution that analyzes historical lead information and predicts whether a lead belongs to the **High Potential** or **Low Potential** category.

The objective is simple: enable smarter lead prioritization, support sales decisions, and help teams focus their efforts where they matter most.

## ◈ 02. Live Application

\<p align="center">

### Experience the project in action

&#x20; \<a href="[https://ficleadscoring.streamlit.app/](https://ficleadscoring.streamlit.app/)">
&#x20;   \<img src="[https://img.shields.io/badge/OPEN%20LIVE%20APPLICATION-Launch%20Streamlit%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/OPEN%20LIVE%20APPLICATION-Launch%20Streamlit%20App-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)" />
&#x20; \</a>

&#x20; \<br/>

**Live URL:** [https://ficleadscoring.streamlit.app/](https://ficleadscoring.streamlit.app/)

\</p>

The interactive application includes:

- **Dashboard Overview** — Explore lead category distribution and key project statistics.
- **Lead Prediction** — Enter lead attributes and generate a predicted lead category.
- **Model Performance** — Compare the performance of different Machine Learning models.
- **About Project** — Understand the business problem, methodology, and project limitations.

## ◈ 03. Business Challenge

| Business Challenge                     | Proposed Solution                 |
| -------------------------------------- | --------------------------------- |
| Manual lead categorization             | Automated ML-based classification |
| Difficulty identifying promising leads | High/Low Potential predictions    |
| Time spent pursuing low-quality leads  | Data-driven prioritization        |
| Limited visibility into lead patterns  | Exploratory Data Analysis         |

**Business Goal:** Build a predictive solution that supports the sales team in identifying and prioritizing potential business opportunities.

## ◈ 04. Dataset Intelligence

The original dataset contains:

| Dataset Attribute            | Value |
| ---------------------------- | ----: |
| Total Records                | 7,422 |
| Original Features            |     9 |
| Records Used for Modeling    | 7,340 |
| High Potential Leads         | 2,849 |
| Low Potential Leads          | 4,491 |
| Excluded Open Status Records |    82 |

### Features Used

- Product_ID
- Source
- Sales_Agent
- Location
- Delivery_Mode
- Created_Year
- Created_Month
- Created_Day
- Created_Hour

Customer mobile numbers and email addresses were excluded from the predictive feature set.

**Data Privacy:** The original customer dataset and database credentials are intentionally excluded from this public repository.

## ◈ 05. Exploratory Data Analysis

The analysis focused on understanding the patterns and characteristics of the sales leads.

Key analytical areas:

- Lead status distribution
- Lead acquisition source analysis
- Sales agent performance
- Conversion rate analysis
- Missing-value identification
- Date and time feature engineering
- High Potential vs. Low Potential distribution

### Key Findings

- Junk Lead was the most frequent original lead status.
- Call was the leading lead source by volume.
- Sales-Agent-4 generated the highest lead volume.
- Overall conversion rate in the original dataset was approximately 11.48%.
- Conversion rates varied across lead sources and sales agents.

These observations provide useful context for understanding the dataset and identifying opportunities for improving sales effectiveness.

## ◈ 06. Machine Learning Methodology

An end-to-end Machine Learning workflow was implemented.

```text
Historical Sales Data
        |
        v
Data Cleaning & Validation
        |
        v
Exploratory Data Analysis
        |
        v
Feature Engineering
        |
        v
Target Classification
        |
        v
Train-Test Split (80:20)
        |
        v
Data Preprocessing
        |
        v
Machine Learning Models
        |
        v
Model Evaluation
        |
        v
Selected Model
        |
        v
Streamlit Prediction App
```

### Target Classification Strategy

The original lead statuses were mapped into two categories:

| High Potential       | Low Potential        |
| -------------------- | -------------------- |
| Potential            | Junk Lead            |
| In Progress Positive | Not Responding       |
| Long Term            | Just Enquiry         |
| CONVERTED            | In Progress Negative |
| converted            | LOST                 |

The `Open` status was excluded because its potential could not be confidently determined.

*Note: This target mapping is an analytical assumption made for this project, not an officially provided target label.*

### Preprocessing Pipeline

- Missing-value imputation
- One-Hot Encoding for categorical features
- Standard Scaling for numerical features
- ColumnTransformer for combined preprocessing
- Stratified train-test splitting

The preprocessing steps were integrated into the model pipelines to maintain consistent transformations during training and prediction.

## ◈ 07. Model Performance & Evaluation

Three Machine Learning models were trained and evaluated.

| Model                        | Accuracy | High Potential Recall | High Potential F1 |
| ---------------------------- | -------: | --------------------: | ----------------: |
| Logistic Regression          |   72.48% |                   55% |               61% |
| Random Forest                |   71.87% |                   56% |               61% |
| Balanced Logistic Regression |   70.57% |               **73%** |           **66%** |

### Selected Model: Balanced Logistic Regression

The Balanced Logistic Regression model was selected as the preferred candidate.

**Why?**

Accuracy alone does not represent the complete business objective.

For this project, identifying promising leads is particularly important. The balanced model achieved a higher recall of 73% for High Potential leads, compared with 55% and 56% for the other models.

This makes it more suitable for the project's lead-identification priority, despite a lower overall accuracy.

\<blockquote>
&#x20; \*\*Key Insight:\*\* The preferred model prioritizes identifying more potentially valuable leads rather than maximizing overall accuracy alone.
\</blockquote>

## ◈ 08. Technology Stack

| Category          | Technologies              |
| ----------------- | ------------------------- |
| Programming       | Python                    |
| Data Manipulation | Pandas, NumPy             |
| Visualization     | Matplotlib, Seaborn       |
| Machine Learning  | Scikit-learn              |
| Database          | MySQL, SQLAlchemy         |
| Model Persistence | Joblib                    |
| Development       | Jupyter Notebook, VS Code |
| Web Application   | Streamlit                 |
| Version Control   | Git, GitHub               |
| Deployment        | Streamlit Community Cloud |

## ◈ 09. Repository Structure

```text
fic-lead-scoring/
│
├── app.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── notebooks/
│   └── Sales_Effectiveness_Lead_Prediction.ipynb
│
└── models/
    ├── best_lead_prediction_model.pkl
    └── model_comparison.csv
```

## ◈ 10. Run the Project Locally

Want to explore the application on your own machine?

### Prerequisites

- Python 3.10 or higher
- Git
- VS Code (recommended)

### Step 1 — Clone the Repository

```bash
git clone https://github.com/4kayasitayashu/fic-lead-scoring.git
```

### Step 2 — Navigate to the Project

```bash
cd fic-lead-scoring
```

### Step 3 — Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4 — Activate the Environment (Windows CMD)

```bash
.venv\Scripts\activate.bat
```

### Step 5 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6 — Launch the Application

```bash
streamlit run app.py
```

### Local Application URL

```text
http://localhost:8501
```

The application will open in your default browser.

## ◈ 11. Deployment

The application is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

| Deployment Component | Configuration                         |
| -------------------- | ------------------------------------- |
| Platform             | Streamlit Community Cloud             |
| Repository           | 4kayasitayashu/fic-lead-scoring       |
| Branch               | main                                  |
| Main Application     | app.py                                |
| Dependencies         | requirements.txt                      |
| Model Artifact       | models/best_lead_prediction_model.pkl |

**Explore the deployed application:**
[https://ficleadscoring.streamlit.app/](https://ficleadscoring.streamlit.app/)

## ◈ 12. Business Recommendations

Based on the analytical findings:

1. Prioritize High Potential leads for timely follow-ups.
2. Use lead source performance to guide acquisition strategies.
3. Monitor sales agent conversion rates alongside lead volumes.
4. Review low-potential predictions before automatically discarding leads.
5. Periodically retrain and evaluate the model using updated sales data.

## ◈ 13. Limitations & Future Scope

### Current Limitations

- Lead category labels are based on an assumed mapping of existing statuses.
- The `Open` category was excluded from model training.
- Evaluation was performed using a train-test split.
- Predicted probabilities are model estimates, not guaranteed conversion probabilities.
- Model performance may change as customer behavior and sales patterns evolve.

### Future Enhancements

- Add real-time CRM integration.
- Implement automated model retraining.
- Introduce lead scoring and prioritization.
- Monitor model drift and prediction quality.
- Add explainable AI using SHAP.
- Build advanced sales performance analytics.

## ◈ 14. Project Deliverables

| Deliverable                       | Availability |
| --------------------------------- | ------------ |
| Exploratory Data Analysis         | Included     |
| Data Preprocessing                | Included     |
| ML Model Comparison               | Included     |
| Trained Model                     | Included     |
| Interactive Streamlit Application | Live         |
| Project Notebook                  | Included     |
| Documentation                     | Included     |

## ◈ 15. Connect & Explore

**GitHub Repository:**
[https://github.com/4kayasitayashu/fic-lead-scoring](https://github.com/4kayasitayashu/fic-lead-scoring)

**Live Application:**
[https://ficleadscoring.streamlit.app/](https://ficleadscoring.streamlit.app/)

---

\<p align="center">

**Built with Python, Machine Learning & Streamlit.**

&#x20; \<br/>

*Turning Sales Data into Smarter Decisions.*

\<br/>\<br/>

⭐ If you find this project interesting, consider giving the repository a star!

\</p>
