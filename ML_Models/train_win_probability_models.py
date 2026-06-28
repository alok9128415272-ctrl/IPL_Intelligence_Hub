from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "Data_Cleaned" / "ml_match_training_dataset.csv"
REPORT_PATH = PROJECT_ROOT / "Reports" / "MODEL_COMPARISON_REPORT.md"
MODEL_PATH = PROJECT_ROOT / "Saved_Models" / "win_probability_model.joblib"


FEATURES = [
    "team",
    "opponent",
    "venue",
    "toss_decision",
    "team_toss_win",
    "team_historical_win_rate",
    "opponent_historical_win_rate",
]
TARGET = "target_win"


def build_preprocessor() -> ColumnTransformer:
    categorical_features = ["team", "opponent", "venue", "toss_decision"]
    numeric_features = ["team_toss_win", "team_historical_win_rate", "opponent_historical_win_rate"]

    return ColumnTransformer(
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


def candidate_models() -> dict[str, object]:
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
        "Decision Tree": DecisionTreeClassifier(max_depth=8, min_samples_leaf=8, random_state=42, class_weight="balanced"),
        "Random Forest": RandomForestClassifier(
            n_estimators=300,
            max_depth=8,
            min_samples_leaf=8,
            random_state=42,
            class_weight="balanced",
        ),
    }


def evaluate_model(name: str, pipeline: Pipeline, x_train, x_test, y_train, y_test) -> dict[str, object]:
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)
    probabilities = pipeline.predict_proba(x_test)[:, 1]
    cv_scores = cross_val_score(pipeline, x_train, y_train, cv=5, scoring="roc_auc")

    return {
        "name": name,
        "pipeline": pipeline,
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions, zero_division=0),
        "recall": recall_score(y_test, predictions, zero_division=0),
        "f1": f1_score(y_test, predictions, zero_division=0),
        "roc_auc": roc_auc_score(y_test, probabilities),
        "cv_auc_mean": cv_scores.mean(),
        "classification_report": classification_report(y_test, predictions),
    }


def main() -> None:
    df = pd.read_csv(DATA_PATH).dropna(subset=[TARGET])
    x = df[FEATURES]
    y = df[TARGET]

    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, random_state=42, stratify=y
    )

    results = []
    for name, model in candidate_models().items():
        pipeline = Pipeline(steps=[("preprocessor", build_preprocessor()), ("classifier", model)])
        results.append(evaluate_model(name, pipeline, x_train, x_test, y_train, y_test))

    best = max(results, key=lambda item: item["roc_auc"])
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best["pipeline"], MODEL_PATH)

    lines = [
        "# Match Win Probability Model Comparison",
        "",
        f"Rows used: {len(df):,}",
        f"Train rows: {len(x_train):,}",
        f"Test rows: {len(x_test):,}",
        f"Saved best model: `{MODEL_PATH.name}`",
        "",
        "| Model | Accuracy | Precision | Recall | F1 | ROC AUC | CV ROC AUC |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    for result in results:
        lines.append(
            f"| {result['name']} | {result['accuracy']:.3f} | {result['precision']:.3f} | "
            f"{result['recall']:.3f} | {result['f1']:.3f} | {result['roc_auc']:.3f} | "
            f"{result['cv_auc_mean']:.3f} |"
        )

    lines.extend(
        [
            "",
            "## Best Model",
            "",
            f"The selected model is **{best['name']}** because it produced the highest ROC AUC on the test data.",
            "",
            "## Beginner Explanation",
            "",
            "- Accuracy: how often the model predicts win/loss correctly.",
            "- Precision: when the model predicts a win, how often it is right.",
            "- Recall: how many actual wins the model successfully finds.",
            "- F1 Score: balance between precision and recall.",
            "- ROC AUC: how well the model separates wins from losses across probability thresholds.",
            "- Cross Validation: repeats evaluation on multiple data splits to reduce luck.",
            "",
            "## Classification Report",
            "",
            "```text",
            best["classification_report"],
            "```",
        ]
    )

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(REPORT_PATH)
    print(MODEL_PATH)


if __name__ == "__main__":
    main()
