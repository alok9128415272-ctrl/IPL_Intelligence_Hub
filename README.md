# IPL Intelligence Hub

Advanced Cricket Analytics, Business Intelligence, Machine Learning, and Decision Support System for IPL strategy.

## Business Problem

IPL teams work with large volumes of historical and live cricket data, but decision-makers need clean insights quickly:

- Which players should be selected?
- Which bowlers are best in death overs?
- Does toss decision matter at a venue?
- Which team is stronger while chasing?
- What is the likely winning probability?
- Which players should be auction targets?

## Project Solution

IPL Intelligence Hub converts raw cricket data into business-ready strategy intelligence using:

- Python data engineering
- Historical Cricsheet IPL data
- Live cricket API integration templates
- Live Cricbuzz public-score snapshot ingestion
- MySQL warehouse design
- Advanced SQL business analysis
- Custom player and bowler scoring
- Machine learning win probability model
- Power BI/Tableau dashboard blueprint
- Professional reports and documentation

## Current Verified Outputs

- Historical matches parsed: 1,243
- Ball-by-ball deliveries parsed: 295,732
- Batting player score records: 738
- Bowling player score records: 577
- Cleaned CSV layer created
- Data validation script passed
- MySQL database loaded and verified
- Live cricket snapshots fetched and stored
- Interactive BI dashboard HTML generated
- Match win probability model trained
- Saved model created: `Saved_Models/win_probability_model.joblib`
- Sample prediction script verified

## Project Structure

```text
IPL_Intelligence_Hub/
|-- Data_Raw/
|-- Data_Cleaned/
|-- Data_API/
|-- Data_Warehouse/
|-- Python_Notebooks/
|-- Python_Scripts/
|-- Scripts/
|-- SQL_Database/
|-- API/
|-- ETL/
|-- ML_Models/
|-- Saved_Models/
|-- PowerBI_Dashboard/
|-- Tableau_Dashboard/
|-- Reports/
|-- Documentation/
|-- Images/
|-- Dashboard_Screenshots/
|-- Logs/
|-- Tests/
|-- config.py
|-- main.py
|-- requirements.txt
```

## Key Analytics Features

### Player Performance Score

Combines:

- runs
- strike rate
- average runs
- consistency
- match impact rate

### Bowler Performance Score

Combines:

- wickets
- economy
- bowling average
- bowling strike rate
- death-over wicket rate

### Match Win Probability

Model inputs:

- team
- opponent
- venue
- toss decision
- toss win flag
- historical team win rate
- historical opponent win rate

Model comparison includes:

- Logistic Regression
- Decision Tree
- Random Forest

## How To Run

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run setup check:

```powershell
python main.py
```

Validate cleaned data:

```powershell
python Tests\validate_cleaned_data.py
```

Rebuild historical datasets:

```powershell
python Scripts\build_ipl_datasets.py
```

Train model comparison:

```powershell
python ML_Models\train_win_probability_models.py
```

Run sample prediction:

```powershell
python Python_Scripts\predict_match_win_probability.py
```

Start live API refresh after adding `.env` API key:

```powershell
python ETL\refresh_live_data.py
```

Fetch Cricbuzz public live-score snapshot:

```powershell
python Python_Scripts\fetch_cricbuzz_live.py
```

Generate interactive BI dashboard:

```powershell
python Python_Scripts\build_interactive_bi_dashboard.py
```

Run dynamic web dashboard:

```powershell
python Dashboard_App\app.py
```

Open:

```text
http://127.0.0.1:8050
```

Dynamic dashboard features:

- season filter
- team filter
- player search
- minimum matches slider
- team strategy tab
- live cricket refresh button
- live records table
- win probability prediction form

## MySQL

Run scripts in MySQL Workbench:

1. `SQL_Database/01_create_database_and_tables.sql`
2. `SQL_Database/04_views_procedures_triggers.sql`
3. `SQL_Database/02_business_analysis_queries.sql`
4. `SQL_Database/05_advanced_business_queries.sql`

Load CSV files using:

```powershell
python ETL\load_cleaned_to_mysql.py
```

## Documentation

- `Documentation/STEP_01_PROJECT_SETUP.md`
- `Documentation/API_SETUP_GUIDE.md`
- `Documentation/API_DOCUMENTATION.md`
- `Documentation/ARCHITECTURE.md`
- `Documentation/DATA_DICTIONARY.md`
- `Documentation/TECHNICAL_DOCUMENTATION.md`
- `Documentation/USER_MANUAL.md`

## Reports

- `Reports/BUSINESS_INSIGHTS_REPORT.md`
- `Reports/TECHNICAL_REPORT.md`
- `Reports/MODEL_COMPARISON_REPORT.md`
- `Reports/INTERVIEW_QUESTIONS.md`
- `Reports/RESUME_POINTS.md`

## Dashboard Pages

1. Executive Overview
2. Player Intelligence
3. Team Strategy
4. Prediction Dashboard
5. Deep Analytics
6. Live Analytics

## Recruiter Story

This project demonstrates the ability to build a complete analytics product, not just a dashboard. It includes data ingestion, cleaning, warehouse design, SQL analysis, machine learning, API integration, automation, dashboard planning, documentation, and business storytelling.
