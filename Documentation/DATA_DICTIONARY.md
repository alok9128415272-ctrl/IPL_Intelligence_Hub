# Data Dictionary

## matches.csv

| Column | Meaning | Business Use |
|---|---|---|
| match_id | Unique match identifier | Join key across match and delivery tables |
| season | IPL season | Season trend analysis |
| match_date | Match date | Time-series reporting |
| city | City where match was played | Location analysis |
| venue | Stadium/ground name | Venue advantage analysis |
| team_1 | First team | Match-level team comparison |
| team_2 | Second team | Match-level team comparison |
| toss_winner | Team that won toss | Toss impact analysis |
| toss_decision | Bat/field decision | Strategy evaluation |
| winner | Match winner | Win/loss analysis |
| win_by_runs | Run margin | Dominant batting wins |
| win_by_wickets | Wicket margin | Chase strength |
| player_of_match | Award winner | Impact player analysis |
| match_type | League/playoff/final label | Pressure match analysis |

## deliveries.csv

| Column | Meaning | Business Use |
|---|---|---|
| match_id | Match identifier | Join deliveries to matches |
| innings | Innings number | First innings vs chase analysis |
| batting_team | Batting side | Team scoring patterns |
| bowling_team | Bowling side | Defensive patterns |
| over | Over number | Phase analysis |
| phase | Powerplay/Middle/Death | Tactical phase analysis |
| batter | Batter name | Player batting metrics |
| bowler | Bowler name | Player bowling metrics |
| batter_runs | Runs credited to batter | Batting score |
| extras | Extra runs | Discipline analysis |
| total_runs | Runs from delivery | Run rate analysis |
| is_legal_ball | Legal delivery flag | Overs and strike rate |
| is_wicket | Any wicket flag | Wicket events |
| is_batter_wicket | Bowler-credited wicket flag | Bowling performance |
| wicket_kind | Type of wicket | Dismissal pattern |

## batting_player_scores.csv

| Column | Meaning |
|---|---|
| player | Batter name |
| matches | Matches represented in data |
| innings | Batting innings |
| runs | Total runs |
| balls | Legal balls faced |
| average_runs | Average runs per innings |
| strike_rate | Runs per 100 balls |
| consistency | Stability score based on innings variation |
| win_impact_rate | Share of innings in winning matches |
| impact_rate | Share of high-impact innings |
| player_performance_score | Weighted batting intelligence score |

## bowling_player_scores.csv

| Column | Meaning |
|---|---|
| player | Bowler name |
| balls | Legal balls bowled |
| runs_conceded | Total runs conceded |
| wickets | Bowler-credited wickets |
| overs | Balls divided by six |
| economy | Runs conceded per over |
| bowling_average | Runs conceded per wicket |
| strike_rate | Balls per wicket |
| death_wicket_rate | Wickets per death-over ball |
| bowler_performance_score | Weighted bowling intelligence score |

## ml_match_training_dataset.csv

| Column | Meaning |
|---|---|
| team | Team being evaluated |
| opponent | Opposing team |
| venue | Match venue |
| toss_decision | Toss decision |
| team_toss_win | Whether evaluated team won toss |
| team_historical_win_rate | Team win rate before/within engineered history |
| opponent_historical_win_rate | Opponent comparable win rate |
| target_win | 1 if evaluated team won, else 0 |
