# Notebook Plan

Use these notebook names when you want to present the project step by step:

## 01_data_collection_and_cleaning.ipynb

Explain:

- Data source
- Raw JSON structure
- Missing values
- Match-level table
- Ball-by-ball table

Use code from:

```text
Scripts/build_ipl_datasets.py
```

## 02_player_and_bowler_intelligence.ipynb

Explain:

- Player Performance Score
- Bowler Performance Score
- Top Impact Players
- Consistent Players
- Match Winners

Use files:

- `batting_player_scores.csv`
- `bowling_player_scores.csv`

## 03_team_venue_phase_analysis.ipynb

Explain:

- Team win rates
- Venue run rates
- Powerplay, middle, and death-over patterns
- Toss analysis

Use files:

- `team_summary.csv`
- `venue_summary.csv`
- `phase_summary.csv`
- `matches.csv`

## 04_match_prediction_model.ipynb

Explain:

- Feature selection
- Train/test split
- Random Forest model
- Accuracy
- ROC AUC
- Prediction probability

Use code from:

```text
Scripts/train_match_prediction_model.py
```
