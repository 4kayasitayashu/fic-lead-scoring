
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from datetime import date, time

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FicZon | Lead Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "best_lead_prediction_model.pkl"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except Exception as e:
    st.error(f"Could not load the trained model: {e}")
    st.stop()

# Get dropdown categories from the trained encoder
encoder = (
    model.named_steps["preprocessor"]
    .named_transformers_["cat"]
    .named_steps["encoder"]
)

product_options, source_options, agent_options, location_options, delivery_options = [
    [str(value) for value in categories]
    for categories in encoder.categories_
]

# --------------------------------------------------
# 3. SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("📊 FicZon Inc.")
st.sidebar.caption("Sales Effectiveness & Lead Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard Overview",
        "Lead Prediction",
        "Model Performance",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.success("Machine Learning Model Loaded")

# --------------------------------------------------
# 4. DASHBOARD OVERVIEW
# --------------------------------------------------

if page == "Dashboard Overview":

    st.title("📊 Sales Effectiveness Dashboard")
    st.write(
        "Machine Learning powered lead categorization "
        "for FicZon Inc."
    )

    st.divider()

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Leads", "7,422")
    col2.metric("High Potential", "2,849")
    col3.metric("Low Potential", "4,491")
    col4.metric("Preferred Model Accuracy", "70.57%")

    st.caption(
        "82 Open leads were excluded from model training "
        "because their potential category was unclear."
    )

    st.divider()

    # Lead category distribution
    st.subheader("Lead Category Distribution")

    category_data = pd.DataFrame({
        "Lead Category": ["High Potential", "Low Potential"],
        "Number of Leads": [2849, 4491]
    })

    col1, col2 = st.columns(2)

    with col1:
        st.bar_chart(
            category_data.set_index("Lead Category"),
            y="Number of Leads"
        )

    with col2:
        st.dataframe(
            category_data,
            hide_index=True,
            use_container_width=True
        )

        st.info(
            "Low Potential leads represent approximately "
            "61.2% of the classified dataset."
        )

    st.divider()

    st.subheader("Project Model Comparison")

    comparison = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Random Forest",
            "Balanced Logistic Regression"
        ],
        "Accuracy (%)": [72.48, 71.87, 70.57],
        "High Potential Recall (%)": [55, 56, 73],
        "High Potential Precision (%)": [68, 66, 60]
    })

    st.bar_chart(
        comparison.set_index("Model")[
            ["Accuracy (%)", "High Potential Recall (%)"]
        ]
    )

    st.dataframe(
        comparison,
        hide_index=True,
        use_container_width=True
    )

# --------------------------------------------------
# 5. LEAD PREDICTION
# --------------------------------------------------

elif page == "Lead Prediction":

    st.title("🎯 Lead Category Prediction")

    st.write(
        "Enter lead information below to predict whether "
        "the lead is High Potential or Low Potential."
    )

    st.info(
        "The prediction uses your trained Balanced Logistic "
        "Regression model."
    )

    with st.form("lead_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            product_id = st.selectbox(
                "Product ID",
                product_options
            )

            source = st.selectbox(
                "Lead Source",
                source_options
            )

            sales_agent = st.selectbox(
                "Sales Agent",
                agent_options
            )

        with col2:
            location = st.selectbox(
                "Location",
                location_options
            )

            delivery_mode = st.selectbox(
                "Delivery Mode",
                delivery_options
            )

            lead_date = st.date_input(
                "Lead Created Date",
                value=date.today()
            )

        lead_time = st.time_input(
            "Lead Created Time",
            value=time(10, 0)
        )

        submitted = st.form_submit_button(
            "🔍 Predict Lead Category",
            use_container_width=True
        )

    if submitted:

        input_data = pd.DataFrame([{
            "Product_ID": product_id,
            "Source": source,
            "Sales_Agent": sales_agent,
            "Location": location,
            "Delivery_Mode": delivery_mode,
            "Created_Year": lead_date.year,
            "Created_Month": lead_date.month,
            "Created_Day": lead_date.day,
            "Created_Hour": lead_time.hour
        }])

        prediction = model.predict(input_data)[0]

        probabilities = model.predict_proba(input_data)[0]
        class_names = list(model.classes_)

        predicted_index = class_names.index(prediction)
        probability = probabilities[predicted_index] * 100

        st.divider()
        st.subheader("Prediction Result")

        if prediction == "High Potential":
            st.success("🟢 High Potential Lead")
            st.write(
                "This lead is predicted to have high sales potential. "
                "Consider prioritizing follow-up."
            )
        else:
            st.warning("🟡 Low Potential Lead")
            st.write(
                "This lead is predicted to have low sales potential. "
                "Review the lead before prioritizing follow-up."
            )

        col1, col2 = st.columns(2)

        col1.metric("Predicted Category", prediction)
        col2.metric("Model Probability", f"{probability:.2f}%")

        st.caption(
            "Model probability is not a guarantee of actual conversion. "
            "Predictions should support, not replace, sales-team judgment."
        )

        with st.expander("View submitted lead information"):
            st.dataframe(input_data, hide_index=True)

# --------------------------------------------------
# 6. MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    st.title("📈 Machine Learning Model Performance")

    st.write(
        "Comparison of the three classification models "
        "developed during this project."
    )

    performance_data = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Random Forest",
            "Balanced Logistic Regression"
        ],
        "Accuracy (%)": [72.48, 71.87, 70.57],
        "High Potential Precision (%)": [68, 66, 60],
        "High Potential Recall (%)": [55, 56, 73],
        "High Potential F1-score (%)": [61, 61, 66]
    })

    st.subheader("Model Comparison")
    st.dataframe(
        performance_data,
        hide_index=True,
        use_container_width=True
    )

    st.subheader("Accuracy Comparison")
    st.bar_chart(
        performance_data.set_index("Model")["Accuracy (%)"]
    )

    st.subheader("High Potential Recall Comparison")
    st.bar_chart(
        performance_data.set_index("Model")[
            "High Potential Recall (%)"
        ]
    )

    st.success(
        "Balanced Logistic Regression is the preferred model "
        "because it achieved the highest High Potential recall (73%)."
    )

    st.caption(
        "Metrics are from the held-out test dataset. "
        "Precision, recall and F1-score are rounded."
    )

# --------------------------------------------------
# 7. ABOUT PROJECT
# --------------------------------------------------

elif page == "About Project":

    st.title("ℹ️ About This Project")

    st.subheader("Business Problem")

    st.write(
        """
        FicZon Inc. wants to improve sales effectiveness by identifying
        promising leads. This project uses Machine Learning to classify
        leads into High Potential and Low Potential categories.
        """
    )

    st.subheader("Dataset Information")

    st.write("""
    - Total records: 7,422
    - Classified records used for training: 7,340
    - Excluded Open records: 82
    - Original columns: 9
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Pandas and NumPy
    - Matplotlib and Seaborn
    - Scikit-learn
    - Streamlit
    - MySQL
    """)

    st.subheader("Final Model")

    st.write("Balanced Logistic Regression")

    st.write("""
    - Accuracy: 70.57%
    - High Potential Recall: 73%
    - High Potential Precision: 60%
    - High Potential F1-score: 66%
    """)

    st.warning(
        "The High Potential and Low Potential categories are based "
        "on an assumed mapping of the original Status values. "
        "They are not independently verified business labels."
    )

# --------------------------------------------------
# 8. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "FicZon Inc. | Sales Effectiveness & Lead Prediction "
    "| Data Science Project"
)
