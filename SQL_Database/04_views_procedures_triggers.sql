USE ipl_intelligence_hub;

CREATE OR REPLACE VIEW vw_team_win_rate AS
SELECT
    team,
    matches,
    wins,
    ROUND(wins / NULLIF(matches, 0) * 100, 2) AS win_rate_percent
FROM team_summary;

CREATE OR REPLACE VIEW vw_top_batting_impact_players AS
SELECT
    player,
    matches,
    runs,
    strike_rate,
    impact_rate,
    win_impact_rate,
    player_performance_score
FROM batting_player_scores
WHERE matches >= 10
ORDER BY player_performance_score DESC;

CREATE OR REPLACE VIEW vw_top_bowling_impact_players AS
SELECT
    player,
    matches,
    wickets,
    economy,
    bowling_average,
    death_wicket_rate,
    bowler_performance_score
FROM bowling_player_scores
WHERE matches >= 10
ORDER BY bowler_performance_score DESC;

CREATE OR REPLACE VIEW vw_toss_impact AS
SELECT
    toss_decision,
    COUNT(*) AS matches,
    SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) AS toss_winner_wins,
    ROUND(SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) / COUNT(*) * 100, 2) AS toss_winner_win_percent
FROM matches
WHERE toss_winner IS NOT NULL
GROUP BY toss_decision;

CREATE OR REPLACE VIEW vw_phase_strategy AS
SELECT
    batting_team,
    phase,
    runs,
    wickets,
    balls,
    run_rate,
    wickets_per_over
FROM phase_summary
ORDER BY batting_team, phase;

DELIMITER //

CREATE PROCEDURE sp_player_profile(IN p_player VARCHAR(100))
BEGIN
    SELECT
        'Batting' AS profile_type,
        player,
        matches,
        runs AS primary_metric,
        strike_rate AS efficiency_metric,
        player_performance_score AS score
    FROM batting_player_scores
    WHERE player = p_player
    UNION ALL
    SELECT
        'Bowling' AS profile_type,
        player,
        matches,
        wickets AS primary_metric,
        economy AS efficiency_metric,
        bowler_performance_score AS score
    FROM bowling_player_scores
    WHERE player = p_player;
END//

CREATE PROCEDURE sp_team_venue_record(IN p_team VARCHAR(100))
BEGIN
    SELECT
        venue,
        COUNT(*) AS matches,
        SUM(CASE WHEN winner = p_team THEN 1 ELSE 0 END) AS wins,
        ROUND(SUM(CASE WHEN winner = p_team THEN 1 ELSE 0 END) / COUNT(*) * 100, 2) AS win_rate_percent
    FROM matches
    WHERE team_1 = p_team OR team_2 = p_team
    GROUP BY venue
    HAVING matches >= 2
    ORDER BY win_rate_percent DESC, matches DESC;
END//

DELIMITER ;

CREATE TABLE IF NOT EXISTS api_refresh_audit (
    audit_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    source_name VARCHAR(100),
    refresh_status VARCHAR(30),
    records_received INT,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS live_match_snapshots (
    snapshot_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    provider_match_id VARCHAR(100),
    match_name VARCHAR(200),
    status_text VARCHAR(200),
    raw_json JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_live_match_created_at (created_at),
    INDEX idx_live_provider_match (provider_match_id)
);

DELIMITER //

CREATE TRIGGER trg_api_refresh_status_check
BEFORE INSERT ON api_refresh_audit
FOR EACH ROW
BEGIN
    IF NEW.refresh_status NOT IN ('SUCCESS', 'FAILED', 'PARTIAL') THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'refresh_status must be SUCCESS, FAILED, or PARTIAL';
    END IF;
END//

DELIMITER ;
