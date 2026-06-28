# Technical Documentation

## Main Components

| Component | File/Folder | Purpose |
|---|---|---|
| Dataset builder | `Scripts/build_ipl_datasets.py` | Parses Cricsheet IPL JSON and creates cleaned CSVs |
| Chart generator | `Scripts/create_project_visuals.py` | Creates dashboard-ready images |
| Baseline ML | `Scripts/train_match_prediction_model.py` | Trains first Random Forest model |
| Advanced ML comparison | `ML_Models/train_win_probability_models.py` | Compares Logistic Regression, Decision Tree, and Random Forest |
| Prediction utility | `Python_Scripts/predict_match_win_probability.py` | Loads saved model and predicts win probability |
| API client | `Python_Scripts/api_client.py` | Fetches live cricket API data |
| Cricbuzz live scraper | `Python_Scripts/fetch_cricbuzz_live.py` | Fetches public live score snapshots and loads them to MySQL |
| Interactive BI builder | `Python_Scripts/build_interactive_bi_dashboard.py` | Generates dashboard HTML and Excel BI workbook |
| Live scheduler | `ETL/refresh_live_data.py` | Refreshes API snapshots every few minutes |
| MySQL loader | `ETL/load_cleaned_to_mysql.py` | Loads cleaned CSV files into MySQL |
| Data validation | `Tests/validate_cleaned_data.py` | Checks important files, columns, and row counts |

## Run Order

1. Build/refresh historical datasets:

```powershell
python Scripts\build_ipl_datasets.py
```

2. Validate cleaned data:

```powershell
python Tests\validate_cleaned_data.py
```

3. Train model comparison:

```powershell
python ML_Models\train_win_probability_models.py
```

4. Test prediction:

```powershell
python Python_Scripts\predict_match_win_probability.py
```

5. Generate visuals:

```powershell
python Scripts\create_project_visuals.py
```

6. Load MySQL after database setup:

```powershell
python ETL\load_cleaned_to_mysql.py
```

7. Start live API refresh after adding API key:

```powershell
python ETL\refresh_live_data.py
```

8. Fetch public live-score snapshot:

```powershell
python Python_Scripts\fetch_cricbuzz_live.py
```

9. Generate interactive BI dashboard:

```powershell
python Python_Scripts\build_interactive_bi_dashboard.py
```

## Configuration

Secrets and local settings belong in `.env`.

Use `.env.example` as the template.

Never commit `.env` to GitHub.

## Data Quality Rules

- `matches.match_id` must be unique.
- `deliveries` should contain more than 100,000 rows for IPL history.
- Player score tables must contain scoring columns.
- Raw files should not be edited manually.

## Model Notes

The current model is a portfolio-ready baseline. It uses:

- team
- opponent
- venue
- toss decision
- toss win flag
- historical team win rates

Future improvements:

- playing XI strength
- current season form
- player availability
- pitch behavior
- weather
- live innings state
