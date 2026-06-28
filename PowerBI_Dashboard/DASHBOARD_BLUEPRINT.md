# Power BI Dashboard Blueprint

## Dashboard Name

IPL Intelligence Hub: Executive Cricket Strategy Dashboard

## Data Sources

Use either:

- MySQL tables from `ipl_intelligence_hub`, or
- CSV files from `Data_Cleaned`

Recommended for portfolio:

Use MySQL as the main source because it demonstrates a stronger BI architecture.

## Data Model

Suggested relationships:

- `matches[match_id]` one-to-many `deliveries[match_id]`
- `batting_player_scores[player]` connects to player slicers
- `bowling_player_scores[player]` connects to player slicers
- `team_summary[team]` connects to team slicers
- `venue_summary[venue]` connects to venue slicers

## Page 1: Executive Overview

KPIs:

- Total Matches
- Total Runs
- Total Wickets
- Total Teams
- Seasons Covered
- Live API Refresh Status

Visuals:

- Matches by season
- Team win rate bar chart
- Toss winner win percentage
- Top venues by matches

Business question:

Which teams, venues, and seasons define IPL performance trends?

## Page 2: Player Intelligence

KPIs:

- Top Batter Score
- Top Bowler Score
- Total Batters
- Total Bowlers

Visuals:

- Player Performance Score leaderboard
- Bowler Performance Score leaderboard
- Player comparison table
- Strike rate vs runs scatter plot
- Economy vs wickets scatter plot

Business question:

Which players create the highest measurable match impact?

## Page 3: Team Strategy

Visuals:

- Team win trend
- Powerplay run rate by team
- Death-over wickets by bowling team
- Venue win record
- Toss decision split

Business question:

How should a team adjust strategy by opponent, venue, and match phase?

## Page 4: Prediction Dashboard

Visuals:

- Predicted winning probability
- Model comparison metrics
- Feature explanation panel
- Historical win-rate comparison

Business question:

How likely is a team to win based on available pre-match factors?

## Page 5: Deep Analytics

Visuals:

- Powerplay, middle, death phase comparison
- Run distribution
- Manhattan chart concept
- Worm chart concept
- Partnership analysis placeholder

Business question:

Where exactly is a team winning or losing tactical control?

## Page 6: Live Analytics

Visuals:

- Live match score
- Current run rate
- Required run rate
- Live player stats
- Live bowler stats
- Live match timeline
- API refresh timestamp

Business question:

What is happening right now, and how should the match strategy change?

## Recommended Design Style

- Use dark navy, white, and IPL accent colors carefully.
- Keep KPI cards compact.
- Use slicers for season, team, venue, and player.
- Avoid clutter; each page should answer one business theme.
- Add tooltip pages for player and venue details.

## Portfolio Screenshots

Save final screenshots in:

```text
Dashboard_Screenshots/
```
