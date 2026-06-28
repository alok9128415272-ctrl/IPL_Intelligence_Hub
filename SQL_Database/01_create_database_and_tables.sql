CREATE DATABASE IF NOT EXISTS ipl_intelligence_hub;
USE ipl_intelligence_hub;

DROP TABLE IF EXISTS deliveries;
DROP TABLE IF EXISTS matches;
DROP TABLE IF EXISTS batting_player_scores;
DROP TABLE IF EXISTS bowling_player_scores;
DROP TABLE IF EXISTS team_summary;
DROP TABLE IF EXISTS venue_summary;
DROP TABLE IF EXISTS phase_summary;
DROP TABLE IF EXISTS ml_match_training_dataset;

CREATE TABLE matches (
    match_id VARCHAR(30) PRIMARY KEY,
    season VARCHAR(20),
    match_date DATE,
    city VARCHAR(100),
    venue VARCHAR(200),
    team_1 VARCHAR(100),
    team_2 VARCHAR(100),
    toss_winner VARCHAR(100),
    toss_decision VARCHAR(20),
    winner VARCHAR(100),
    result VARCHAR(50),
    win_by_runs INT,
    win_by_wickets INT,
    player_of_match VARCHAR(200),
    match_type VARCHAR(100),
    team_1_players TEXT,
    team_2_players TEXT
);

CREATE TABLE deliveries (
    delivery_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    match_id VARCHAR(30),
    season VARCHAR(20),
    match_date DATE,
    venue VARCHAR(200),
    city VARCHAR(100),
    innings INT,
    batting_team VARCHAR(100),
    bowling_team VARCHAR(100),
    over_number INT,
    ball INT,
    phase VARCHAR(20),
    batter VARCHAR(100),
    non_striker VARCHAR(100),
    bowler VARCHAR(100),
    batter_runs INT,
    extras INT,
    total_runs INT,
    is_legal_ball INT,
    is_wicket INT,
    player_out VARCHAR(200),
    wicket_kind VARCHAR(100),
    is_batter_wicket INT,
    winner VARCHAR(100),
    toss_winner VARCHAR(100),
    toss_decision VARCHAR(20),
    INDEX idx_deliveries_match (match_id),
    INDEX idx_deliveries_batter (batter),
    INDEX idx_deliveries_bowler (bowler),
    INDEX idx_deliveries_team_phase (batting_team, phase)
);

CREATE TABLE batting_player_scores (
    player VARCHAR(100) PRIMARY KEY,
    matches INT,
    innings INT,
    runs INT,
    balls INT,
    average_runs DECIMAL(10,2),
    fifties INT,
    hundreds INT,
    fours INT,
    sixes INT,
    winning_innings INT,
    impact_innings INT,
    score_std DECIMAL(10,2),
    latest_season VARCHAR(20),
    strike_rate DECIMAL(10,2),
    consistency DECIMAL(12,6),
    win_impact_rate DECIMAL(10,4),
    impact_rate DECIMAL(10,4),
    player_performance_score DECIMAL(10,2)
);

CREATE TABLE bowling_player_scores (
    player VARCHAR(100) PRIMARY KEY,
    matches INT,
    balls INT,
    runs_conceded INT,
    wickets INT,
    death_balls INT,
    death_wickets INT,
    latest_season VARCHAR(20),
    overs DECIMAL(10,2),
    economy DECIMAL(10,2),
    bowling_average DECIMAL(10,2),
    strike_rate DECIMAL(10,2),
    death_wicket_rate DECIMAL(10,4),
    bowler_performance_score DECIMAL(10,2)
);

CREATE TABLE team_summary (
    team VARCHAR(100) PRIMARY KEY,
    matches INT,
    wins INT,
    toss_wins INT,
    win_rate DECIMAL(10,2),
    toss_win_rate DECIMAL(10,2)
);

CREATE TABLE venue_summary (
    venue VARCHAR(200),
    innings INT,
    runs INT,
    wickets INT,
    balls INT,
    matches INT,
    run_rate DECIMAL(10,2)
);

CREATE TABLE phase_summary (
    phase VARCHAR(20),
    batting_team VARCHAR(100),
    runs INT,
    wickets INT,
    balls INT,
    run_rate DECIMAL(10,2),
    wickets_per_over DECIMAL(10,2)
);

CREATE TABLE ml_match_training_dataset (
    match_id VARCHAR(30),
    season VARCHAR(20),
    match_date DATE,
    team VARCHAR(100),
    opponent VARCHAR(100),
    venue VARCHAR(200),
    toss_winner VARCHAR(100),
    toss_decision VARCHAR(20),
    team_toss_win INT,
    team_historical_win_rate DECIMAL(10,4),
    opponent_historical_win_rate DECIMAL(10,4),
    target_win INT
);
