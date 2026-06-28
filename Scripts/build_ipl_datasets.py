from __future__ import annotations

import json
import math
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_ZIP = PROJECT_ROOT / "Data_Raw" / "ipl_json.zip"
EXTRACT_DIR = PROJECT_ROOT / "Data_Raw" / "ipl_json"
CLEAN_DIR = PROJECT_ROOT / "Data_Cleaned"


def safe_divide(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0


def normalize_series(series: pd.Series) -> pd.Series:
    minimum = series.min()
    maximum = series.max()
    if pd.isna(minimum) or pd.isna(maximum) or math.isclose(maximum, minimum):
        return pd.Series(np.zeros(len(series)), index=series.index)
    return (series - minimum) / (maximum - minimum)


def latest_label(values: pd.Series) -> str:
    labels = values.dropna().astype(str)
    return labels.max() if not labels.empty else ""


TEAM_NAME_MAP = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
}


def canonical_team(team: str | None) -> str | None:
    if team is None:
        return None
    return TEAM_NAME_MAP.get(team, team)


def extract_raw_zip() -> None:
    if not RAW_ZIP.exists():
        raise FileNotFoundError(f"Raw zip not found: {RAW_ZIP}")
    EXTRACT_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(RAW_ZIP, "r") as zip_ref:
        zip_ref.extractall(EXTRACT_DIR)


def parse_matches() -> tuple[pd.DataFrame, pd.DataFrame]:
    match_rows = []
    delivery_rows = []

    for json_file in sorted(EXTRACT_DIR.glob("*.json")):
        with json_file.open("r", encoding="utf-8") as file:
            payload = json.load(file)

        info = payload.get("info", {})
        event = info.get("event", {})
        outcome = info.get("outcome", {})
        toss = info.get("toss", {})
        dates = info.get("dates", [])
        raw_teams = info.get("teams", [])
        teams = [canonical_team(team) for team in raw_teams]
        players = info.get("players", {})

        match_id = json_file.stem
        winner = canonical_team(outcome.get("winner"))
        result = outcome.get("result")
        by_runs = outcome.get("by", {}).get("runs", 0)
        by_wickets = outcome.get("by", {}).get("wickets", 0)
        venue = info.get("venue")
        city = info.get("city")
        season = event.get("season") or info.get("season")
        match_date = dates[0] if dates else None
        match_type = event.get("match_number") or event.get("stage") or info.get("match_type")
        team_1 = teams[0] if len(teams) > 0 else None
        team_2 = teams[1] if len(teams) > 1 else None
        raw_team_1 = raw_teams[0] if len(raw_teams) > 0 else None
        raw_team_2 = raw_teams[1] if len(raw_teams) > 1 else None
        toss_winner = canonical_team(toss.get("winner"))
        toss_decision = toss.get("decision")

        match_rows.append(
            {
                "match_id": match_id,
                "season": season,
                "match_date": match_date,
                "city": city,
                "venue": venue,
                "team_1": team_1,
                "team_2": team_2,
                "toss_winner": toss_winner,
                "toss_decision": toss_decision,
                "winner": winner,
                "result": result,
                "win_by_runs": by_runs,
                "win_by_wickets": by_wickets,
                "player_of_match": ", ".join(info.get("player_of_match", [])),
                "match_type": match_type,
                "team_1_players": ", ".join(players.get(raw_team_1, [])) if raw_team_1 else "",
                "team_2_players": ", ".join(players.get(raw_team_2, [])) if raw_team_2 else "",
            }
        )

        innings_data = payload.get("innings", [])
        for innings_index, innings in enumerate(innings_data, start=1):
            batting_team = canonical_team(innings.get("team"))
            bowling_team = next((team for team in teams if team != batting_team), None)
            for over in innings.get("overs", []):
                over_number = over.get("over")
                for ball_index, delivery in enumerate(over.get("deliveries", []), start=1):
                    runs = delivery.get("runs", {})
                    extras = delivery.get("extras", {})
                    wickets = delivery.get("wickets", [])
                    wicket_players = [w.get("player_out") for w in wickets]
                    wicket_kinds = [w.get("kind") for w in wickets]
                    legal_ball = 0 if ("wides" in extras) else 1

                    delivery_rows.append(
                        {
                            "match_id": match_id,
                            "season": season,
                            "match_date": match_date,
                            "venue": venue,
                            "city": city,
                            "innings": innings_index,
                            "batting_team": batting_team,
                            "bowling_team": bowling_team,
                            "over": over_number,
                            "ball": ball_index,
                            "phase": (
                                "Powerplay"
                                if over_number <= 5
                                else "Middle"
                                if over_number <= 15
                                else "Death"
                            ),
                            "batter": delivery.get("batter"),
                            "non_striker": delivery.get("non_striker"),
                            "bowler": delivery.get("bowler"),
                            "batter_runs": runs.get("batter", 0),
                            "extras": runs.get("extras", 0),
                            "total_runs": runs.get("total", 0),
                            "is_legal_ball": legal_ball,
                            "is_wicket": 1 if wickets else 0,
                            "player_out": ", ".join([p for p in wicket_players if p]),
                            "wicket_kind": ", ".join([k for k in wicket_kinds if k]),
                            "is_batter_wicket": 1
                            if any(k not in ["run out", "retired hurt", "retired out", "obstructing the field"] for k in wicket_kinds)
                            else 0,
                            "winner": winner,
                            "toss_winner": toss_winner,
                            "toss_decision": toss_decision,
                        }
                    )

    return pd.DataFrame(match_rows), pd.DataFrame(delivery_rows)


def create_batting_stats(deliveries: pd.DataFrame, matches: pd.DataFrame) -> pd.DataFrame:
    innings_scores = (
        deliveries.groupby(["match_id", "innings", "batter"], as_index=False)
        .agg(
            runs=("batter_runs", "sum"),
            balls=("is_legal_ball", "sum"),
            fours=("batter_runs", lambda x: int((x == 4).sum())),
            sixes=("batter_runs", lambda x: int((x == 6).sum())),
            team=("batting_team", "first"),
            season=("season", "first"),
            winner=("winner", "first"),
        )
        .rename(columns={"batter": "player"})
    )
    innings_scores["strike_rate"] = innings_scores.apply(lambda r: safe_divide(r["runs"] * 100, r["balls"]), axis=1)
    innings_scores["won_match"] = (innings_scores["team"] == innings_scores["winner"]).astype(int)
    innings_scores["impact_innings"] = ((innings_scores["runs"] >= 30) & (innings_scores["strike_rate"] >= 130)).astype(int)

    batting = (
        innings_scores.groupby("player", as_index=False)
        .agg(
            matches=("match_id", "nunique"),
            innings=("match_id", "count"),
            runs=("runs", "sum"),
            balls=("balls", "sum"),
            average_runs=("runs", "mean"),
            fifties=("runs", lambda x: int(((x >= 50) & (x < 100)).sum())),
            hundreds=("runs", lambda x: int((x >= 100).sum())),
            fours=("fours", "sum"),
            sixes=("sixes", "sum"),
            winning_innings=("won_match", "sum"),
            impact_innings=("impact_innings", "sum"),
            score_std=("runs", "std"),
            latest_season=("season", latest_label),
        )
    )
    batting["strike_rate"] = batting.apply(lambda r: safe_divide(r["runs"] * 100, r["balls"]), axis=1)
    batting["consistency"] = 1 / (1 + batting["score_std"].fillna(0))
    batting["win_impact_rate"] = batting.apply(lambda r: safe_divide(r["winning_innings"], r["innings"]), axis=1)
    batting["impact_rate"] = batting.apply(lambda r: safe_divide(r["impact_innings"], r["innings"]), axis=1)

    batting["player_performance_score"] = (
        normalize_series(batting["runs"]) * 35
        + normalize_series(batting["strike_rate"]) * 20
        + normalize_series(batting["average_runs"]) * 20
        + normalize_series(batting["consistency"]) * 10
        + normalize_series(batting["impact_rate"]) * 15
    ).round(2)

    batting = batting.sort_values("player_performance_score", ascending=False)
    return batting


def create_bowling_stats(deliveries: pd.DataFrame) -> pd.DataFrame:
    bowling = (
        deliveries.groupby("bowler", as_index=False)
        .agg(
            matches=("match_id", "nunique"),
            balls=("is_legal_ball", "sum"),
            runs_conceded=("total_runs", "sum"),
            wickets=("is_batter_wicket", "sum"),
            death_balls=("phase", lambda x: int((x == "Death").sum())),
            death_wickets=("is_batter_wicket", lambda x: int(x[deliveries.loc[x.index, "phase"] == "Death"].sum())),
            latest_season=("season", latest_label),
        )
        .rename(columns={"bowler": "player"})
    )
    bowling["overs"] = bowling["balls"] / 6
    bowling["economy"] = bowling.apply(lambda r: safe_divide(r["runs_conceded"], r["overs"]), axis=1)
    bowling["bowling_average"] = bowling.apply(lambda r: safe_divide(r["runs_conceded"], r["wickets"]), axis=1)
    bowling["strike_rate"] = bowling.apply(lambda r: safe_divide(r["balls"], r["wickets"]), axis=1)
    bowling["death_wicket_rate"] = bowling.apply(lambda r: safe_divide(r["death_wickets"], r["death_balls"]), axis=1)

    bowling["bowler_performance_score"] = (
        normalize_series(bowling["wickets"]) * 35
        + (1 - normalize_series(bowling["economy"])) * 25
        + (1 - normalize_series(bowling["bowling_average"].replace(0, np.nan).fillna(bowling["bowling_average"].max()))) * 20
        + (1 - normalize_series(bowling["strike_rate"].replace(0, np.nan).fillna(bowling["strike_rate"].max()))) * 10
        + normalize_series(bowling["death_wicket_rate"]) * 10
    ).round(2)

    bowling = bowling.sort_values("bowler_performance_score", ascending=False)
    return bowling


def create_team_venue_stats(deliveries: pd.DataFrame, matches: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    team_rows = []
    for _, match in matches.iterrows():
        for team in [match["team_1"], match["team_2"]]:
            if not team:
                continue
            team_rows.append(
                {
                    "match_id": match["match_id"],
                    "season": match["season"],
                    "team": team,
                    "venue": match["venue"],
                    "toss_winner": match["toss_winner"],
                    "toss_decision": match["toss_decision"],
                    "won": int(team == match["winner"]),
                    "toss_won": int(team == match["toss_winner"]),
                }
            )
    team_match = pd.DataFrame(team_rows)
    team_summary = (
        team_match.groupby("team", as_index=False)
        .agg(matches=("match_id", "count"), wins=("won", "sum"), toss_wins=("toss_won", "sum"))
    )
    team_summary["win_rate"] = (team_summary["wins"] / team_summary["matches"] * 100).round(2)
    team_summary["toss_win_rate"] = (team_summary["toss_wins"] / team_summary["matches"] * 100).round(2)

    venue_summary = (
        deliveries.groupby(["venue", "innings"], as_index=False)
        .agg(runs=("total_runs", "sum"), wickets=("is_wicket", "sum"), balls=("is_legal_ball", "sum"), matches=("match_id", "nunique"))
    )
    venue_summary["run_rate"] = venue_summary.apply(lambda r: safe_divide(r["runs"] * 6, r["balls"]), axis=1).round(2)

    phase_summary = (
        deliveries.groupby(["phase", "batting_team"], as_index=False)
        .agg(runs=("total_runs", "sum"), wickets=("is_wicket", "sum"), balls=("is_legal_ball", "sum"))
    )
    phase_summary["run_rate"] = phase_summary.apply(lambda r: safe_divide(r["runs"] * 6, r["balls"]), axis=1).round(2)
    phase_summary["wickets_per_over"] = phase_summary.apply(lambda r: safe_divide(r["wickets"] * 6, r["balls"]), axis=1).round(2)

    return team_summary, venue_summary, phase_summary


def create_ml_dataset(matches: pd.DataFrame) -> pd.DataFrame:
    rows = []
    team_history = defaultdict(lambda: {"matches": 0, "wins": 0})

    for _, match in matches.sort_values("match_date").iterrows():
        teams = [match["team_1"], match["team_2"]]
        if not all(teams) or not match["winner"]:
            continue

        team_a, team_b = teams
        a_hist = team_history[team_a]
        b_hist = team_history[team_b]

        rows.append(
            {
                "match_id": match["match_id"],
                "season": match["season"],
                "match_date": match["match_date"],
                "team": team_a,
                "opponent": team_b,
                "venue": match["venue"],
                "toss_winner": match["toss_winner"],
                "toss_decision": match["toss_decision"],
                "team_toss_win": int(team_a == match["toss_winner"]),
                "team_historical_win_rate": safe_divide(a_hist["wins"], a_hist["matches"]),
                "opponent_historical_win_rate": safe_divide(b_hist["wins"], b_hist["matches"]),
                "target_win": int(team_a == match["winner"]),
            }
        )

        for team in teams:
            team_history[team]["matches"] += 1
            if team == match["winner"]:
                team_history[team]["wins"] += 1

    return pd.DataFrame(rows)


def create_analysis_tables(matches: pd.DataFrame, deliveries: pd.DataFrame) -> dict[str, pd.DataFrame]:
    batting = create_batting_stats(deliveries, matches)
    bowling = create_bowling_stats(deliveries)
    team_summary, venue_summary, phase_summary = create_team_venue_stats(deliveries, matches)
    ml_dataset = create_ml_dataset(matches)

    top_impact_players = batting[batting["innings"] >= 20].head(25)
    consistent_players = batting[batting["innings"] >= 20].sort_values(["consistency", "runs"], ascending=[False, False]).head(25)
    rising_players = batting[batting["latest_season"].astype(str).str.contains("2024|2025|2026", regex=True, na=False)].head(25)
    match_winners = batting[batting["innings"] >= 20].sort_values(["winning_innings", "player_performance_score"], ascending=False).head(25)

    return {
        "matches": matches,
        "deliveries": deliveries,
        "batting_player_scores": batting,
        "bowling_player_scores": bowling,
        "team_summary": team_summary,
        "venue_summary": venue_summary,
        "phase_summary": phase_summary,
        "ml_match_training_dataset": ml_dataset,
        "top_impact_players": top_impact_players,
        "consistent_players": consistent_players,
        "rising_players": rising_players,
        "match_winners": match_winners,
    }


def main() -> None:
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    extract_raw_zip()
    matches, deliveries = parse_matches()
    tables = create_analysis_tables(matches, deliveries)

    for name, table in tables.items():
        output_path = CLEAN_DIR / f"{name}.csv"
        table.to_csv(output_path, index=False, encoding="utf-8")
        print(f"Created {output_path} ({len(table):,} rows)")


if __name__ == "__main__":
    main()
