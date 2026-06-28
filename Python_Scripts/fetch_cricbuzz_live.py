from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import pandas as pd
import requests
from bs4 import BeautifulSoup

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import DATA_API_DIR, MYSQL_CONFIG


CRICBUZZ_LIVE_URL = "https://www.cricbuzz.com/cricket-match/live-scores"


def title_from_href(href: str, title: str) -> str:
    if title and title.lower() != "live score":
        return title
    slug = href.rstrip("/").split("/")[-1]
    readable = unquote(slug).replace("-", " ").strip()
    return readable.title() if readable else title


def fetch_live_matches() -> list[dict[str, str]]:
    response = requests.get(
        CRICBUZZ_LIVE_URL,
        timeout=30,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    matches: dict[str, dict[str, str]] = {}

    for link in soup.find_all("a", href=True):
        href = link["href"]
        title = link.get("title", "").strip()
        if "/live-cricket-scores/" not in href or not title:
            continue

        match_id = href.split("/live-cricket-scores/")[-1].split("/")[0]
        if not match_id.isdigit():
            continue

        matches[match_id] = {
            "provider": "cricbuzz_public_page",
            "provider_match_id": match_id,
            "title": title_from_href(href, title),
            "url": f"https://www.cricbuzz.com{href}",
            "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        }

    return list(matches.values())


def save_snapshot(matches: list[dict[str, str]]) -> Path:
    DATA_API_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    output_path = DATA_API_DIR / f"{timestamp}_cricbuzz_live_matches.json"
    payload = {
        "source": CRICBUZZ_LIVE_URL,
        "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
        "record_count": len(matches),
        "matches": matches,
    }
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return output_path


def save_flat_csv(matches: list[dict[str, str]]) -> Path:
    DATA_API_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_API_DIR / "latest_live_matches.csv"
    pd.DataFrame(matches).to_csv(output_path, index=False)
    return output_path


def load_to_mysql(matches: list[dict[str, str]]) -> None:
    if not matches:
        return

    from sqlalchemy import create_engine
    from sqlalchemy.engine import URL

    url = URL.create(
        drivername="mysql+mysqlconnector",
        username=MYSQL_CONFIG["user"],
        password=MYSQL_CONFIG["password"],
        host=MYSQL_CONFIG["host"],
        port=MYSQL_CONFIG["port"],
        database=MYSQL_CONFIG["database"],
    )
    engine = create_engine(url)

    df = pd.DataFrame(matches)
    df = df.rename(columns={"title": "match_name"})
    df["status_text"] = df["match_name"]
    df["raw_json"] = df.apply(lambda row: json.dumps(row.to_dict()), axis=1)
    df[["provider_match_id", "match_name", "status_text", "raw_json"]].to_sql(
        "live_match_snapshots",
        con=engine,
        if_exists="append",
        index=False,
    )


def main() -> None:
    matches = fetch_live_matches()
    json_path = save_snapshot(matches)
    csv_path = save_flat_csv(matches)
    load_to_mysql(matches)

    print(f"Fetched live match records: {len(matches)}")
    print(f"Saved JSON: {json_path}")
    print(f"Saved CSV: {csv_path}")
    for match in matches[:10]:
        print(f"- {match['provider_match_id']}: {match['title']}")


if __name__ == "__main__":
    main()
