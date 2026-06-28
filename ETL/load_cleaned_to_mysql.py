from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import DATA_CLEANED_DIR, MYSQL_CONFIG


TABLE_FILES = {
    "matches": "matches.csv",
    "deliveries": "deliveries.csv",
    "batting_player_scores": "batting_player_scores.csv",
    "bowling_player_scores": "bowling_player_scores.csv",
    "team_summary": "team_summary.csv",
    "venue_summary": "venue_summary.csv",
    "phase_summary": "phase_summary.csv",
    "ml_match_training_dataset": "ml_match_training_dataset.csv",
}


def mysql_engine():
    url = URL.create(
        drivername="mysql+mysqlconnector",
        username=MYSQL_CONFIG["user"],
        password=MYSQL_CONFIG["password"],
        host=MYSQL_CONFIG["host"],
        port=MYSQL_CONFIG["port"],
        database=MYSQL_CONFIG["database"],
    )
    return create_engine(url)


def load_table(table_name: str, file_name: str) -> None:
    csv_path = DATA_CLEANED_DIR / file_name
    if not csv_path.exists():
        raise FileNotFoundError(f"Missing cleaned file: {csv_path}")

    df = pd.read_csv(csv_path)
    if "over" in df.columns:
        df = df.rename(columns={"over": "over_number"})

    engine = mysql_engine()
    df.to_sql(table_name, con=engine, if_exists="replace", index=False, chunksize=5000)
    print(f"Loaded {len(df):,} rows into {table_name}")


def main() -> None:
    for table_name, file_name in TABLE_FILES.items():
        load_table(table_name, file_name)


if __name__ == "__main__":
    main()
