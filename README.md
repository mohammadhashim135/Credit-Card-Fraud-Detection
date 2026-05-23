# 💳 AI Powered Credit Card Fraud Detection System

An AI-powered fraud detection dashboard built with Streamlit that analyzes credit card transactions and predicts fraudulent activity using Machine Learning.

---

# 📌 Overview

This project uses Machine Learning and Streamlit to build an interactive fraud detection platform capable of:

- Detecting suspicious transactions
- Visualizing fraud trends
- Predicting fraud probability
- Analyzing uploaded transaction datasets

The application is built using the popular Credit Card Fraud Detection dataset and a Random Forest Classifier.

---

## 🚀 Features

| Feature | Description |
|----------|-------------|
| 🔍 **Real-Time Fraud Prediction** | Predicts whether a transaction is fraudulent or genuine |
| 📂 **CSV Upload Detection** | Upload transaction datasets and detect fraud automatically |
| 📊 **Interactive Analytics Dashboard** | Visualize fraud trends, distributions, and transaction patterns |
| 🤖 **Machine Learning Model** | Random Forest Classifier trained on transaction data |
| 📈 **Performance Metrics** | Accuracy, Precision, Recall, F1 Score & Confusion Matrix |
| 🎨 **Modern UI** | Dark-themed professional Streamlit dashboard |
| 💾 **Download Results** | Export fraud detection results as CSV |

---

# 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Scikit-learn**
- **Pandas**
- **NumPy**
- **Plotly**
- **Matplotlib**
- **Joblib**
- **Git & GitHub**

---

# 🏗️ Installation & Setup

## 1. Clone Repository

```bash
git clone https://github.com/mohammadhashim135/Credit-Card-Fraud-Detection.git
cd Credit-Card-Fraud-Detection
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv venv
```

Activate it.

### Mac / Linux

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Add Dataset

Place:

```text
creditcard.csv
```

inside:

```text
data/
```

Final structure:

```text
data/creditcard.csv
```

---

## 5. Run Application

```bash
streamlit run app.py
```

---

# 🤖 Train the Model

1. Open the Streamlit app
2. Navigate to:
   - **Train Model**
3. Click:
   - **Train Model**

This generates:

```text
model/fraud_model.pkl
```

---

# 📝 Usage Guide

## 🔍 Real-Time Prediction

- Go to **Prediction**
- Enter transaction values
- Click **Check Transaction**
- View fraud probability and prediction

---

## 📂 CSV Fraud Detection

- Go to **Upload CSV**
- Upload transaction dataset
- View fraud analysis
- Download prediction results

---

# 📂 Project Structure

```bash
Credit-Card-Fraud-Detection/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── creditcard.csv
│
├── model/
│
├── utils/
│   ├── preprocessing.py
│   └── charts.py
│
└── venv/
```
---
## **Contributing** 🤝
Contributions are welcome! If you’d like to improve feel free to fork the repo and submit a pull request.

### **Steps to Contribute:**

### **1. Fork the repository**

### **2. Create a new branch:**

```bash
git checkout -b feature-branch
```

### **3. Make your changes and commit:**

```bash
git commit -m "Added new feature"
```
### **4. Push to the branch:**

```bash
git push origin feature-branch
```
### **5. Open a Pull Request**
---
## **License** 📜
This project is licensed under the MIT License.

💡 Developed with ❤️ by [Mohammad Hashim](https://github.com/mohammadhashim135/Credit-Card-Fraud-Detection.git)


