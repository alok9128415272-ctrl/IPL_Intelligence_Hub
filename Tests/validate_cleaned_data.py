from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_DIR = PROJECT_ROOT / "Data_Cleaned"


def require_columns(df: pd.DataFrame, columns: list[str], file_name: str) -> None:
    missing = [column for column in columns if column not in df.columns]
    if missing:
        raise AssertionError(f"{file_name} missing columns: {missing}")


def main() -> None:
    matches = pd.read_csv(CLEAN_DIR / "matches.csv")
    deliveries = pd.read_csv(CLEAN_DIR / "deliveries.csv")
    batting = pd.read_csv(CLEAN_DIR / "batting_player_scores.csv")
    bowling = pd.read_csv(CLEAN_DIR / "bowling_player_scores.csv")

    require_columns(matches, ["match_id", "season", "team_1", "team_2", "winner"], "matches.csv")
    require_columns(deliveries, ["match_id", "innings", "batting_team", "bowling_team", "batter", "bowler"], "deliveries.csv")
    require_columns(batting, ["player", "runs", "strike_rate", "player_performance_score"], "batting_player_scores.csv")
    require_columns(bowling, ["player", "wickets", "economy", "bowler_performance_score"], "bowling_player_scores.csv")

    if matches["match_id"].duplicated().any():
        raise AssertionError("matches.csv has duplicate match_id values.")
    if len(deliveries) < 100000:
        raise AssertionError("deliveries.csv has fewer rows than expected for IPL ball-by-ball data.")

    print("Cleaned data validation passed.")
    print(f"Matches: {len(matches):,}")
    print(f"Deliveries: {len(deliveries):,}")
    print(f"Batters: {len(batting):,}")
    print(f"Bowlers: {len(bowling):,}")


if __name__ == "__main__":
    main()
