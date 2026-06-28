# Match Win Probability Model Comparison

Rows used: 1,243
Train rows: 932
Test rows: 311
Saved best model: `win_probability_model.joblib`

| Model | Accuracy | Precision | Recall | F1 | ROC AUC | CV ROC AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.508 | 0.497 | 0.493 | 0.495 | 0.511 | 0.523 |
| Decision Tree | 0.518 | 0.506 | 0.553 | 0.528 | 0.532 | 0.471 |
| Random Forest | 0.534 | 0.527 | 0.454 | 0.488 | 0.541 | 0.506 |

## Best Model

The selected model is **Random Forest** because it produced the highest ROC AUC on the test data.

## Beginner Explanation

- Accuracy: how often the model predicts win/loss correctly.
- Precision: when the model predicts a win, how often it is right.
- Recall: how many actual wins the model successfully finds.
- F1 Score: balance between precision and recall.
- ROC AUC: how well the model separates wins from losses across probability thresholds.
- Cross Validation: repeats evaluation on multiple data splits to reduce luck.

## Classification Report

```text
              precision    recall  f1-score   support

           0       0.54      0.61      0.57       159
           1       0.53      0.45      0.49       152

    accuracy                           0.53       311
   macro avg       0.53      0.53      0.53       311
weighted avg       0.53      0.53      0.53       311

```