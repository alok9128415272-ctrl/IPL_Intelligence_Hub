# IPL Intelligence Hub Architecture

## Objective

Build an end-to-end cricket analytics platform that turns historical IPL data and live cricket API data into business-ready insights for strategy, scouting, broadcasting, and executive decision-making.

## Architecture Layers

```mermaid
flowchart LR
    A["Historical Data: Cricsheet JSON"] --> B["Python ETL"]
    C["Live Cricket API"] --> D["API Ingestion"]
    D --> E["Data_API Snapshots"]
    B --> F["Cleaned CSV Layer"]
    E --> F
    F --> G["MySQL Warehouse"]
    G --> H["SQL Business Views"]
    F --> I["Machine Learning Models"]
    I --> J["Saved Win Probability Model"]
    G --> K["Power BI / Tableau Dashboard"]
    J --> K
    K --> L["Business Reports and Recommendations"]
```

## Layer Responsibilities

### Data Sources

- Cricsheet IPL JSON files provide historical match and ball-by-ball data.
- Cricket API responses provide live match score and scorecard data.

### ETL Layer

ETL means extract, transform, and load.

- Extract: read raw JSON/API data.
- Transform: clean, standardize, calculate metrics, and create analytical tables.
- Load: save cleaned CSV files and optionally load them into MySQL.

### Warehouse Layer

MySQL stores structured tables for reporting:

- matches
- deliveries
- batting_player_scores
- bowling_player_scores
- team_summary
- venue_summary
- phase_summary
- ml_match_training_dataset

### Analytics Layer

Python creates:

- Player Performance Score
- Bowler Performance Score
- team strategy metrics
- venue analysis
- phase analysis
- match win probability model

### BI Layer

Power BI or Tableau displays:

- executive KPIs
- player intelligence
- team strategy
- prediction dashboard
- deep cricket analytics
- live analytics page

## Enterprise Design Choices

- Raw data is kept unchanged for auditability.
- Cleaned data is separated from raw data.
- API keys are stored in `.env`, not in code.
- Logs are written for automated jobs.
- Model artifacts are saved separately from model training code.
- Documentation explains both technical implementation and business value.
