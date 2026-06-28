USE ipl_intelligence_hub;

-- 1. Which teams perform best under pressure in death overs?
SELECT
    batting_team AS team,
    SUM(runs) AS death_over_runs,
    SUM(wickets) AS death_over_wickets,
    ROUND(SUM(runs) * 6 / NULLIF(SUM(balls), 0), 2) AS death_over_run_rate,
    ROUND(SUM(wickets) * 6 / NULLIF(SUM(balls), 0), 2) AS death_over_wickets_per_over
FROM phase_summary
WHERE phase = 'Death'
GROUP BY batting_team
HAVING SUM(balls) >= 300
ORDER BY death_over_run_rate DESC;

-- 2. Which players perform better in playoffs / knockout stages?
SELECT
    d.batter AS player,
    COUNT(DISTINCT d.match_id) AS playoff_matches,
    SUM(d.batter_runs) AS playoff_runs,
    SUM(d.is_legal_ball) AS balls_faced,
    ROUND(SUM(d.batter_runs) * 100 / NULLIF(SUM(d.is_legal_ball), 0), 2) AS playoff_strike_rate
FROM deliveries d
JOIN matches m ON d.match_id = m.match_id
WHERE LOWER(m.match_type) LIKE '%final%'
   OR LOWER(m.match_type) LIKE '%qualifier%'
   OR LOWER(m.match_type) LIKE '%eliminator%'
GROUP BY d.batter
HAVING balls_faced >= 30
ORDER BY playoff_runs DESC;

-- 3. Which stadium gives advantage to batting or bowling?
SELECT
    venue,
    innings,
    COUNT(*) AS records,
    SUM(matches) AS match_count_reference,
    ROUND(AVG(run_rate), 2) AS avg_run_rate,
    SUM(wickets) AS total_wickets
FROM venue_summary
GROUP BY venue, innings
HAVING SUM(matches) >= 5
ORDER BY avg_run_rate DESC;

-- 4. Does toss actually impact winning?
SELECT
    toss_won,
    COUNT(*) AS team_match_records,
    SUM(won) AS wins,
    ROUND(SUM(won) * 100 / COUNT(*), 2) AS win_percentage
FROM (
    SELECT team_1 AS team, winner, CASE WHEN team_1 = toss_winner THEN 1 ELSE 0 END AS toss_won,
           CASE WHEN team_1 = winner THEN 1 ELSE 0 END AS won
    FROM matches
    UNION ALL
    SELECT team_2 AS team, winner, CASE WHEN team_2 = toss_winner THEN 1 ELSE 0 END AS toss_won,
           CASE WHEN team_2 = winner THEN 1 ELSE 0 END AS won
    FROM matches
) x
GROUP BY toss_won;

-- 5. Which players have highest match impact?
SELECT
    player,
    matches,
    runs,
    strike_rate,
    average_runs,
    consistency,
    impact_rate,
    player_performance_score
FROM batting_player_scores
WHERE innings >= 20
ORDER BY player_performance_score DESC
LIMIT 25;

-- 6. Best bowlers for pressure situations.
SELECT
    player,
    matches,
    wickets,
    economy,
    bowling_average,
    death_wickets,
    death_wicket_rate,
    bowler_performance_score
FROM bowling_player_scores
WHERE balls >= 300
ORDER BY bowler_performance_score DESC
LIMIT 25;

-- 7. Team strength and weakness by match phase.
SELECT
    batting_team AS team,
    phase,
    runs,
    wickets,
    balls,
    run_rate,
    wickets_per_over
FROM phase_summary
ORDER BY team, FIELD(phase, 'Powerplay', 'Middle', 'Death');
