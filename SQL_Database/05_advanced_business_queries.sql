USE ipl_intelligence_hub;

-- 1. Best chase teams
SELECT
    winner AS team,
    COUNT(*) AS chase_wins
FROM matches
WHERE win_by_wickets > 0
GROUP BY winner
ORDER BY chase_wins DESC;

-- 2. Best batting-first teams
SELECT
    winner AS team,
    COUNT(*) AS batting_first_wins
FROM matches
WHERE win_by_runs > 0
GROUP BY winner
ORDER BY batting_first_wins DESC;

-- 3. Top venues by average run rate
SELECT
    venue,
    ROUND(SUM(runs) / NULLIF(SUM(balls), 0) * 6, 2) AS venue_run_rate,
    SUM(matches) AS innings_records
FROM venue_summary
GROUP BY venue
ORDER BY venue_run_rate DESC;

-- 4. Powerplay run rate by team
SELECT
    batting_team,
    run_rate
FROM phase_summary
WHERE phase = 'Powerplay'
ORDER BY run_rate DESC;

-- 5. Death-over wicket-taking teams
SELECT
    bowling_team,
    COUNT(*) AS death_wickets
FROM deliveries
WHERE phase = 'Death'
  AND is_batter_wicket = 1
GROUP BY bowling_team
ORDER BY death_wickets DESC;

-- 6. Player consistency shortlist
SELECT
    player,
    matches,
    runs,
    strike_rate,
    consistency,
    player_performance_score
FROM batting_player_scores
WHERE matches >= 20
ORDER BY consistency DESC, player_performance_score DESC;

-- 7. Auction value style shortlist
SELECT
    player,
    matches,
    runs,
    strike_rate,
    impact_rate,
    player_performance_score,
    CASE
        WHEN player_performance_score >= 80 THEN 'Premium Retain'
        WHEN player_performance_score >= 65 THEN 'Auction Target'
        WHEN player_performance_score >= 50 THEN 'Squad Option'
        ELSE 'Monitor'
    END AS auction_bucket
FROM batting_player_scores
WHERE matches >= 10
ORDER BY player_performance_score DESC;

-- 8. Window function: rank batters by latest season score
SELECT
    latest_season,
    player,
    runs,
    player_performance_score,
    DENSE_RANK() OVER (
        PARTITION BY latest_season
        ORDER BY player_performance_score DESC
    ) AS season_rank
FROM batting_player_scores;

-- 9. Head-to-head record style query
SELECT
    LEAST(team_1, team_2) AS team_a,
    GREATEST(team_1, team_2) AS team_b,
    COUNT(*) AS matches,
    SUM(CASE WHEN winner = LEAST(team_1, team_2) THEN 1 ELSE 0 END) AS team_a_wins,
    SUM(CASE WHEN winner = GREATEST(team_1, team_2) THEN 1 ELSE 0 END) AS team_b_wins
FROM matches
WHERE winner IS NOT NULL
GROUP BY LEAST(team_1, team_2), GREATEST(team_1, team_2)
ORDER BY matches DESC;

-- 10. Common table expression: pressure performers in playoffs/finals
WITH pressure_matches AS (
    SELECT match_id
    FROM matches
    WHERE LOWER(match_type) LIKE '%final%'
       OR LOWER(match_type) LIKE '%qualifier%'
       OR LOWER(match_type) LIKE '%eliminator%'
),
pressure_runs AS (
    SELECT
        d.batter AS player,
        SUM(d.batter_runs) AS runs,
        COUNT(DISTINCT d.match_id) AS matches
    FROM deliveries d
    INNER JOIN pressure_matches p ON d.match_id = p.match_id
    GROUP BY d.batter
)
SELECT
    player,
    matches,
    runs,
    ROUND(runs / NULLIF(matches, 0), 2) AS runs_per_pressure_match
FROM pressure_runs
WHERE matches >= 2
ORDER BY runs_per_pressure_match DESC;
