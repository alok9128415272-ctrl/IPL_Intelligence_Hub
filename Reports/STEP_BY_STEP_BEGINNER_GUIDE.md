# IPL Intelligence Hub - Beginner Step-by-Step Guide

## Step 1: Open The Project

Project location:

```text
C:\Users\A9128\OneDrive\Documents\New project\IPL_Intelligence_Hub
```

Open this folder in VS Code.

## Step 2: Understand The Project Flow

Raw data goes into:

```text
Data_Raw
```

Python converts raw JSON into clean CSV files:

```text
Scripts/build_ipl_datasets.py
```

Clean files are created in:

```text
Data_Cleaned
```

SQL analysis is written in:

```text
SQL_Database
```

Power BI dashboard should connect to files from:

```text
Data_Cleaned
```

Reports and business storytelling are stored in:

```text
Reports
```

## Step 3: Run The Data Pipeline

Install Python on your machine first. Then open terminal inside the project folder and run:

```bash
python Scripts/build_ipl_datasets.py
```

This creates:

- `matches.csv`
- `deliveries.csv`
- `batting_player_scores.csv`
- `bowling_player_scores.csv`
- `team_summary.csv`
- `venue_summary.csv`
- `phase_summary.csv`
- `ml_match_training_dataset.csv`

## Step 4: Run The Machine Learning Model

```bash
python Scripts/train_match_prediction_model.py
```

Output:

```text
Reports/model_performance.txt
```

## Step 5: Create Charts

```bash
python Scripts/create_project_visuals.py
```

Output images are saved in:

```text
Images
```

## Step 6: Load Data Into MySQL

1. Open MySQL Workbench.
2. Run `SQL_Database/01_create_database_and_tables.sql`.
3. Import CSV files from `Data_Cleaned`.
4. Run `SQL_Database/02_business_analysis_queries.sql`.

## Step 7: Build Power BI Dashboard

1. Open Power BI Desktop.
2. Select `Get Data`.
3. Choose `Text/CSV`.
4. Import cleaned CSV files.
5. Build pages using `PowerBI_Dashboard/DASHBOARD_BLUEPRINT.md`.

## How The Files Connect

```text
Cricsheet IPL JSON
        |
        v
Data_Raw/ipl_json.zip
        |
        v
Scripts/build_ipl_datasets.py
        |
        v
Data_Cleaned/*.csv
        |
        +--> SQL_Database queries
        +--> Power BI dashboard
        +--> ML model
        +--> Reports and insights
```
