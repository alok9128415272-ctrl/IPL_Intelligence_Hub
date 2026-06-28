from __future__ import annotations

import logging
import sys
import time
from pathlib import Path

import schedule

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import LOGS_DIR
from Python_Scripts.api_client import CricketApiError, fetch_current_matches_snapshot


LOGS_DIR.mkdir(parents=True, exist_ok=True)
LOG_PATH = LOGS_DIR / "live_api_refresh.log"

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def refresh_job() -> None:
    try:
        saved_path = fetch_current_matches_snapshot()
        logging.info("Saved live API snapshot: %s", saved_path)
        print(f"Saved live API snapshot: {saved_path}")
    except CricketApiError as exc:
        logging.error("API refresh failed: %s", exc)
        print(f"API refresh failed: {exc}")
    except Exception as exc:
        logging.exception("Unexpected refresh failure")
        print(f"Unexpected refresh failure: {exc}")


def run_scheduler(refresh_minutes: int = 5) -> None:
    schedule.every(refresh_minutes).minutes.do(refresh_job)
    refresh_job()

    print(f"Live refresh scheduler started. Log file: {Path(LOG_PATH).resolve()}")
    print("Press Ctrl+C to stop.")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    run_scheduler()
