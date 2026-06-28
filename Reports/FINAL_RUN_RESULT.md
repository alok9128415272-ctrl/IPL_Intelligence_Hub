# IPL Intelligence Hub - Final Run Result

Run status: completed successfully.

## Pipeline Status

| Module | Status |
|---|---|
| VS Code project open | Completed |
| Setup check | Passed |
| Historical ETL rebuild | Passed |
| Cleaned data validation | Passed |
| Chart generation | Passed |
| ML model comparison | Passed |
| Saved model generation | Passed |
| Sample prediction | Passed |
| Git repository | Clean |

## Generated Dataset Summary

| Output | Rows |
|---|---:|
| matches.csv | 1,243 |
| deliveries.csv | 295,732 |
| batting_player_scores.csv | 738 |
| bowling_player_scores.csv | 577 |
| team_summary.csv | 16 |
| venue_summary.csv | 148 |
| phase_summary.csv | 48 |
| ml_match_training_dataset.csv | 1,243 |
| top_impact_players.csv | 25 |
| consistent_players.csv | 25 |
| rising_players.csv | 25 |
| match_winners.csv | 25 |

## Final Machine Learning Result

Best model: Random Forest

| Model | Accuracy | Precision | Recall | F1 | ROC AUC | CV ROC AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.508 | 0.497 | 0.493 | 0.495 | 0.511 | 0.523 |
| Decision Tree | 0.518 | 0.506 | 0.553 | 0.528 | 0.532 | 0.471 |
| Random Forest | 0.534 | 0.527 | 0.454 | 0.488 | 0.541 | 0.506 |

Sample prediction:

```text
Predicted win probability: 50.6%
```

## Top Teams By Win Rate

| Team | Win Rate |
|---|---:|
| Rising Pune Supergiant | 62.50% |
| Gujarat Titans | 61.04% |
| Chennai Super Kings | 55.64% |
| Mumbai Indians | 53.26% |
| Kolkata Knight Riders | 50.36% |

## Top Batters By Performance Score

| Player | Matches | Runs | Strike Rate | Score |
|---|---:|---:|---:|---:|
| V Kohli | 275 | 9,346 | 134.86 | 56.16 |
| Vivrant Sharma | 1 | 69 | 146.81 | 52.60 |
| DA Warner | 184 | 6,567 | 139.66 | 47.12 |
| RG Sharma | 275 | 7,331 | 132.88 | 46.23 |
| KL Rahul | 149 | 5,828 | 139.16 | 44.98 |

## Top Bowlers By Performance Score

| Player | Matches | Wickets | Economy | Score |
|---|---:|---:|---:|---:|
| YS Chahal | 184 | 233 | 8.15 | 80.48 |
| B Kumar | 206 | 226 | 7.86 | 78.59 |
| SP Narine | 200 | 209 | 6.92 | 76.73 |
| JJ Bumrah | 158 | 190 | 7.44 | 73.94 |
| PP Chawla | 191 | 192 | 8.07 | 73.68 |

## Generated Visuals

- Images/team_win_rate.png
- Images/top_batting_impact_players.png
- Images/top_bowling_impact_players.png
- Images/team_phase_run_rate_heatmap.png

## Generated Reports

- Reports/MODEL_COMPARISON_REPORT.md
- Reports/model_performance.txt
- Reports/BUSINESS_INSIGHTS_REPORT.md
- Reports/TECHNICAL_REPORT.md
- Reports/RESUME_POINTS.md

## External Modules Not Executed

These are ready but require external user credentials/software:

| Module | Requirement |
|---|---|
| Live API refresh | Real cricket API key in `.env` |
| MySQL loading | MySQL server running and database credentials in `.env` |
| Power BI dashboard | Power BI Desktop manual connection |
| GitHub push | GitHub repository URL and login |

## Final Conclusion

The project is now a working portfolio-grade IPL analytics platform. It has historical data engineering, analytics datasets, model training, saved model prediction, SQL layer, dashboard documentation, API ingestion templates, automation scripts, business reports, and recruiter-ready documentation.
