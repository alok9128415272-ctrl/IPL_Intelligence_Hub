# User Manual

## Who Uses This Platform?

- Team analysts use it for match strategy.
- Coaches use it for player and phase planning.
- Broadcasters use it for storytelling.
- Management uses it for player value and performance review.
- Recruiters use the GitHub project to evaluate analytics skill.

## Main Workflows

## 1. Historical Analysis

Open the cleaned files in `Data_Cleaned` or load them into MySQL.

Use this for:

- season trends
- team performance
- player rankings
- toss impact
- venue analysis

## 2. Player Intelligence

Open:

```text
Data_Cleaned/batting_player_scores.csv
Data_Cleaned/bowling_player_scores.csv
```

Use the performance score columns to rank players.

Beginner note:

The score is not a simple total. It combines volume, efficiency, consistency, and match impact.

## 3. Prediction

Train the model:

```powershell
python ML_Models\train_win_probability_models.py
```

Run sample prediction:

```powershell
python Python_Scripts\predict_match_win_probability.py
```

## 4. Live API Data

Create `.env` from `.env.example` and add your API key.

Run:

```powershell
python ETL\refresh_live_data.py
```

The script saves API snapshots in `Data_API` and logs refresh activity in `Logs`.

## 5. Dashboard Usage

Use Power BI Desktop or Tableau to connect to:

- MySQL warehouse tables, or
- CSV files in `Data_Cleaned`

Recommended first dashboard:

- KPI cards for matches, runs, wickets, teams, seasons.
- Win trend line chart.
- Player ranking table.
- Venue performance map/table.
- Toss decision analysis.
- Prediction probability visual.
