from __future__ import annotations

from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "Data_Cleaned" / "ml_match_training_dataset.csv"
REPORT_PATH = PROJECT_ROOT / "Reports" / "model_performance.txt"


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    df = df.dropna(subset=["target_win"])

    features = [
        "team",
        "opponent",
        "venue",
        "toss_decision",
        "team_toss_win",
        "team_historical_win_rate",
        "opponent_historical_win_rate",
    ]
    target = "target_win"

    x = df[features]
    y = df[target]

    categorical_features = ["team", "opponent", "venue", "toss_decision"]
    numeric_features = ["team_toss_win", "team_historical_win_rate", "opponent_historical_win_rate"]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                Pipeline(
                    steps=[
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("encoder", OneHotEncoder(handle_unknown="ignore")),
                    ]
                ),
                categorical_features,
            ),
            (
                "numeric",
                Pipeline(steps=[("imputer", SimpleImputer(strategy="median"))]),
                numeric_features,
            ),
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    max_depth=8,
                    min_samples_leaf=8,
                    random_state=42,
                    class_weight="balanced",
                ),
            ),
        ]
    )

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, random_state=42, stratify=y
    )

    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    probabilities = model.predict_proba(x_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    auc = roc_auc_score(y_test, probabilities)

    sample = x_test.head(5).copy()
    sample["actual_win"] = y_test.head(5).values
    sample["predicted_win_probability"] = probabilities[:5].round(3)

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(
        "\n".join(
            [
                "IPL Match Winning Prediction Model",
                "==================================",
                f"Rows used: {len(df):,}",
                f"Train rows: {len(x_train):,}",
                f"Test rows: {len(x_test):,}",
                f"Accuracy: {accuracy:.3f}",
                f"ROC AUC: {auc:.3f}",
                "",
                "Classification Report:",
                classification_report(y_test, predictions),
                "",
                "Sample Predictions:",
                sample.to_string(index=False),
                "",
                "Beginner note:",
                "This is a baseline model. In a real team environment, player availability, current season form, pitch report, weather, and playing XI strength would improve prediction quality.",
            ]
        ),
        encoding="utf-8",
    )

    print(REPORT_PATH)


if __name__ == "__main__":
    main()
