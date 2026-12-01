from pathlib import Path

import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)
from sklearn.model_selection import train_test_split


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = PROJECT_ROOT / "dataset" / "tickets.csv"
MODEL_PATH = PROJECT_ROOT / "ml" / "ticket_classifier.pkl"
VECTORIZER_PATH = PROJECT_ROOT / "ml" / "vectorizer.pkl"


def main():
    print("Loading dataset...")

    df = pd.read_csv(DATASET_PATH)

    print(f"Total rows: {len(df)}")

    X = df["text"]
    y = df["category"]

    # Use the same split style used during model development.
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.30,
        random_state=42,
        stratify=y,
    )

    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")

    print("\nLoading trained classifier...")

    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    X_test_vectorized = vectorizer.transform(X_test)

    predictions = model.predict(X_test_vectorized)

    accuracy = accuracy_score(
        y_test,
        predictions,
    )

    precision = precision_score(
        y_test,
        predictions,
        average="weighted",
        zero_division=0,
    )

    recall = recall_score(
        y_test,
        predictions,
        average="weighted",
        zero_division=0,
    )

    f1 = f1_score(
        y_test,
        predictions,
        average="weighted",
        zero_division=0,
    )

    print("\n==============================")
    print("CLASSIFICATION EVALUATION")
    print("==============================")

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0,
        )
    )

    labels = sorted(y.unique())

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=labels,
    )

    print("Confusion Matrix:")
    print("Labels:")
    print(labels)
    print(matrix)


if __name__ == "__main__":
    main()
