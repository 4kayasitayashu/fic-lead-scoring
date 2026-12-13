# FicZon Inc. – Sales Effectiveness & Lead Prediction

## Project Overview

This project focuses on improving the sales effectiveness of FicZon Inc. by using Machine Learning to classify leads into **High Potential** and **Low Potential** categories.

The goal is to help the sales team identify promising leads and prioritize follow-ups.

## Business Problem

FicZon Inc. receives leads through multiple sources, including digital channels and website enquiries. Manually categorizing these leads takes time and may lead to missed sales opportunities.

This project uses historical lead data to build a Machine Learning model that predicts lead potential.

## Project Objectives

- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Understand lead status, sources, and sales agent performance.
- Build and compare Machine Learning models.
- Predict whether a lead has High Potential or Low Potential.
- Develop an interactive Streamlit web application.

## Dataset

The original dataset contains 7,422 records and 9 columns.

Features include:
- Created
- Product_ID
- Source
- Sales_Agent
- Location
- Delivery_Mode
- Status

**Privacy note:** The original dataset contains customer contact information. Raw customer data and database credentials are not included in this public repository.

## Data Preparation

- Handled blank and invalid values.
- Converted the Created column into date-time format.
- Created date-based features.
- Mapped lead statuses into High Potential and Low Potential categories.
- Excluded 82 records with the Open status because their potential could not be confidently assigned.
- Used 7,340 records for model training and evaluation.
- Excluded customer mobile numbers and email addresses from model features.

**Target-label assumption:** Potential, In Progress Positive, Long Term, and Converted statuses were mapped to High Potential. Junk Lead, Not Responding, Just Enquiry, In Progress Negative, and Lost were mapped to Low Potential. This mapping is a project assumption, not an officially supplied target label.

## Machine Learning Models

The following models were trained and compared:

1. Logistic Regression
2. Random Forest Classifier
3. Balanced Logistic Regression

### Model Comparison

| Model | Accuracy | High Potential Recall | High Potential F1 |
|---|---:|---:|---:|
| Logistic Regression | 72.48% | 55% | 61% |
| Random Forest | 71.87% | 56% | 61% |
| Balanced Logistic Regression | 70.57% | 73% | 66% |

### Selected Model

**Balanced Logistic Regression** was selected as the preferred model because it achieved the highest recall for High Potential leads.

This helps reduce the number of promising leads that the model misses, although it also creates more false-positive predictions.

## Streamlit Web Application

The interactive application provides:

- Dashboard overview
- Lead category distribution
- Model performance comparison
- Lead prediction using user inputs
- Project information

The application loads the saved model from the `models/` folder and does not require a live database connection.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SQLAlchemy
- MySQL
- Jupyter Notebook
- Joblib
- Streamlit
- Git and GitHub

## Project Structure

```text
fic-lead-scoring/
│
├── app.py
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

## Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/4kayasitayashu/fic-lead-scoring.git
```

### 2. Open the project folder

```bash
cd fic-lead-scoring
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows CMD)

```bash
.venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your browser at:

http://localhost:8501

## Deploy on Streamlit Community Cloud

1. Push the project to GitHub.
2. Visit https://share.streamlit.io/
3. Sign in using your GitHub account.
4. Click **Create app**.
5. Select the repository: `4kayasitayashu/fic-lead-scoring`.
6. Select branch: `main`.
7. Set the main file path to `app.py`.
8. Click **Deploy**.

## Important Notes and Limitations

- The target categories are based on an assumed mapping of the original lead statuses.
- Records with the Open status were excluded from model training.
- Model predictions are estimates and should support, not replace, sales-team decisions.
- The model was evaluated using a train-test split and has not been validated as a production sales system.
- Performance may change when new lead data differs from the training data.

## Project Outcome

This project demonstrates an end-to-end Data Science workflow, from data cleaning and exploratory analysis to Machine Learning model evaluation and interactive application development.

**Developed as a Data Science project for FicZon Inc. – Sales Effectiveness and Lead Prediction.**