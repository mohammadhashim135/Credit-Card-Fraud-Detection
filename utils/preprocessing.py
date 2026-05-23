import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


def load_data():
    df = pd.read_csv("data/creditcard.csv")
    return df


def get_summary(df):

    total_transactions = len(df)

    fraud_cases = len(df[df["Class"] == 1])

    valid_cases = len(df[df["Class"] == 0])

    fraud_percentage = (fraud_cases / total_transactions) * 100

    return {
        "total_transactions": total_transactions,
        "fraud_cases": fraud_cases,
        "valid_cases": valid_cases,
        "fraud_percentage": fraud_percentage
    }


def train_model():

    df = load_data()

    X = df.drop("Class", axis=1)

    y = df["Class"]

    x_train, x_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier()

    model.fit(x_train, y_train)

    y_pred = model.predict(x_test)

    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(y_test, y_pred)

    recall = recall_score(y_test, y_pred)

    f1 = f1_score(y_test, y_pred)

    matrix = confusion_matrix(y_test, y_pred)

    joblib.dump(model, "model/fraud_model.pkl")

    return {
        "model": model,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "matrix": matrix
    }