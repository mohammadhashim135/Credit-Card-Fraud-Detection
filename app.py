import streamlit as st
import joblib
import pandas as pd

from utils.preprocessing import (
    load_data,
    get_summary,
    train_model
)

from utils.charts import (
    fraud_pie_chart,
    amount_histogram
)

st.set_page_config(
    page_title="Fraud Detection System",
    page_icon="💳",
    layout="wide"
)

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stApp {
    background-color: #0E1117;
}

section[data-testid="stSidebar"] {
    background-color: #161A23;
}

div[data-testid="metric-container"] {
    background-color: #1E2330;
    border: 1px solid #313846;
    padding: 20px;
    border-radius: 15px;
}

h1, h2, h3 {
    color: white;
}

</style>
""", unsafe_allow_html=True)

df = load_data()

summary = get_summary(df)

st.markdown("""
# 💳 AI Powered Credit Card Fraud Detection System
### Real-Time Fraud Monitoring Dashboard
""")

st.sidebar.title("💳 Fraud Detection")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "Train Model",
        "Prediction",
        "Upload CSV",
        "Analytics"
    ]
)

if page == "Home":

    st.header("📊 Fraud Detection Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Transactions",
        f"{summary['total_transactions']:,}"
    )

    col2.metric(
        "Fraud Cases",
        f"{summary['fraud_cases']:,}"
    )

    col3.metric(
        "Valid Transactions",
        f"{summary['valid_cases']:,}"
    )

    col4.metric(
        "Fraud %",
        f"{summary['fraud_percentage']:.4f}%"
    )

    st.success("✅ System Active")

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

    st.subheader("Fraudulent Transactions Sample")

    fraud_df = df[df["Class"] == 1]

    st.dataframe(fraud_df.head(10))

elif page == "Train Model":

    st.header("🤖 Train Fraud Detection Model")

    if st.button("Train Model"):

        with st.spinner("Training Model..."):

            results = train_model()

        st.success("Model Trained Successfully")

        col1, col2 = st.columns(2)

        col1.metric(
            "Accuracy",
            f"{results['accuracy']:.4f}"
        )

        col2.metric(
            "F1 Score",
            f"{results['f1']:.4f}"
        )

        col3, col4 = st.columns(2)

        col3.metric(
            "Precision",
            f"{results['precision']:.4f}"
        )

        col4.metric(
            "Recall",
            f"{results['recall']:.4f}"
        )

        st.subheader("Confusion Matrix")

        st.write(results["matrix"])

elif page == "Prediction":

    st.header("🔍 Live Fraud Prediction")

    model = joblib.load("model/fraud_model.pkl")

    col1, col2, col3 = st.columns(3)

    time = col1.number_input("Time", value=10000.0)
    amount = col2.number_input("Amount", value=500.0)
    v1 = col3.number_input("V1", value=0.0)

    col4, col5, col6 = st.columns(3)

    v2 = col4.number_input("V2", value=0.0)
    v3 = col5.number_input("V3", value=0.0)
    v4 = col6.number_input("V4", value=0.0)

    col7, col8, col9 = st.columns(3)

    v5 = col7.number_input("V5", value=0.0)
    v6 = col8.number_input("V6", value=0.0)
    v7 = col9.number_input("V7", value=0.0)

    col10, col11, col12 = st.columns(3)

    v8 = col10.number_input("V8", value=0.0)
    v9 = col11.number_input("V9", value=0.0)
    v10 = col12.number_input("V10", value=0.0)

    col13, col14, col15 = st.columns(3)

    v11 = col13.number_input("V11", value=0.0)
    v12 = col14.number_input("V12", value=0.0)
    v13 = col15.number_input("V13", value=0.0)

    col16, col17, col18 = st.columns(3)

    v14 = col16.number_input("V14", value=0.0)
    v15 = col17.number_input("V15", value=0.0)
    v16 = col18.number_input("V16", value=0.0)

    col19, col20, col21 = st.columns(3)

    v17 = col19.number_input("V17", value=0.0)
    v18 = col20.number_input("V18", value=0.0)
    v19 = col21.number_input("V19", value=0.0)

    col22, col23, col24 = st.columns(3)

    v20 = col22.number_input("V20", value=0.0)
    v21 = col23.number_input("V21", value=0.0)
    v22 = col24.number_input("V22", value=0.0)

    col25, col26, col27 = st.columns(3)

    v23 = col25.number_input("V23", value=0.0)
    v24 = col26.number_input("V24", value=0.0)
    v25 = col27.number_input("V25", value=0.0)

    col28, col29, col30 = st.columns(3)

    v26 = col28.number_input("V26", value=0.0)
    v27 = col29.number_input("V27", value=0.0)
    v28 = col30.number_input("V28", value=0.0)

    if st.button("Check Transaction"):

        data = pd.DataFrame([[
            time,
            v1,
            v2,
            v3,
            v4,
            v5,
            v6,
            v7,
            v8,
            v9,
            v10,
            v11,
            v12,
            v13,
            v14,
            v15,
            v16,
            v17,
            v18,
            v19,
            v20,
            v21,
            v22,
            v23,
            v24,
            v25,
            v26,
            v27,
            v28,
            amount
        ]], columns=[
            'Time',
            'V1',
            'V2',
            'V3',
            'V4',
            'V5',
            'V6',
            'V7',
            'V8',
            'V9',
            'V10',
            'V11',
            'V12',
            'V13',
            'V14',
            'V15',
            'V16',
            'V17',
            'V18',
            'V19',
            'V20',
            'V21',
            'V22',
            'V23',
            'V24',
            'V25',
            'V26',
            'V27',
            'V28',
            'Amount'
        ])

        prediction = model.predict(data)[0]

        probability = model.predict_proba(data)[0][1]

        st.metric(
            "Fraud Probability",
            f"{probability * 100:.2f}%"
        )

        if prediction == 1:
            st.error("🚨 High Risk Fraudulent Transaction Detected")
        else:
            st.success("✅ Genuine Transaction")

elif page == "Upload CSV":

    st.header("📂 Upload CSV Fraud Detection")

    model = joblib.load("model/fraud_model.pkl")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if uploaded_file is not None:

        df_upload = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Dataset")

        st.dataframe(df_upload.head())

        if "Class" in df_upload.columns:
            df_upload = df_upload.drop("Class", axis=1)

        predictions = model.predict(df_upload)

        df_upload["Prediction"] = predictions

        fraud_cases = df_upload[df_upload["Prediction"] == 1]

        genuine_cases = df_upload[df_upload["Prediction"] == 0]

        col1, col2 = st.columns(2)

        col1.metric(
            "Fraud Transactions",
            len(fraud_cases)
        )

        col2.metric(
            "Genuine Transactions",
            len(genuine_cases)
        )

        st.subheader("Fraudulent Transactions")

        st.dataframe(fraud_cases)

        csv = df_upload.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Results",
            csv,
            "fraud_detection_results.csv",
            "text/csv"
        )

elif page == "Analytics":

    st.header("📈 Fraud Analytics Dashboard")

    pie_chart = fraud_pie_chart(df)

    histogram = amount_histogram(df)

    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )

    st.plotly_chart(
        histogram,
        use_container_width=True
    )