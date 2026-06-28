# MySQL CSV Load Guide

## Option 1: MySQL Workbench Import Wizard

Use this beginner-friendly method first.

1. Open MySQL Workbench.
2. Run `01_create_database_and_tables.sql`.
3. Right-click a table.
4. Select `Table Data Import Wizard`.
5. Choose the matching CSV from `Data_Cleaned`.
6. Map columns carefully.
7. Finish import.

## Important Column Note

The CSV file `deliveries.csv` has a column named `over`.

In MySQL, `OVER` can conflict with SQL window function syntax, so the SQL table uses:

```sql
over_number
```

When importing `deliveries.csv`, map CSV column `over` to table column `over_number`.

## Recommended Import Order

1. `matches.csv`
2. `deliveries.csv`
3. `batting_player_scores.csv`
4. `bowling_player_scores.csv`
5. `team_summary.csv`
6. `venue_summary.csv`
7. `phase_summary.csv`
8. `ml_match_training_dataset.csv`

## After Import

Run:

```sql
SELECT COUNT(*) FROM matches;
SELECT COUNT(*) FROM deliveries;
SELECT COUNT(*) FROM batting_player_scores;
```

Expected approximate counts:

- matches: 1,243
- deliveries: 295,732
- batting players: 738
