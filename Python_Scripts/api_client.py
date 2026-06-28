from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

from config import CRICKET_API_BASE_URL, CRICKET_API_KEY, DATA_API_DIR


class CricketApiError(RuntimeError):
    """Raised when the cricket API returns an unusable response."""


class CricketApiClient:
    def __init__(self, api_key: str = CRICKET_API_KEY, base_url: str = CRICKET_API_BASE_URL):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")

    def _request(self, endpoint: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        if not self.api_key:
            raise CricketApiError("CRICKET_API_KEY is missing. Copy .env.example to .env and add your key.")

        request_params = dict(params or {})
        request_params["apikey"] = self.api_key
        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        response = requests.get(url, params=request_params, timeout=30)

        if response.status_code == 401:
            raise CricketApiError("API rejected the key. Check CRICKET_API_KEY in .env.")
        if response.status_code == 429:
            raise CricketApiError("API rate limit reached. Wait before refreshing again.")
        if response.status_code >= 400:
            raise CricketApiError(f"API request failed: HTTP {response.status_code} - {response.text[:300]}")

        try:
            return response.json()
        except ValueError as exc:
            raise CricketApiError("API returned non-JSON data.") from exc

    def current_matches(self, offset: int = 0) -> dict[str, Any]:
        return self._request("currentMatches", {"offset": offset})

    def match_scorecard(self, match_id: str) -> dict[str, Any]:
        return self._request("match_scorecard", {"id": match_id})

    def save_snapshot(self, payload: dict[str, Any], name: str) -> Path:
        DATA_API_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        output_path = DATA_API_DIR / f"{timestamp}_{name}.json"
        output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return output_path


def fetch_current_matches_snapshot() -> Path:
    client = CricketApiClient()
    payload = client.current_matches()
    return client.save_snapshot(payload, "current_matches")


def fetch_with_retry(endpoint_func, retries: int = 3, delay_seconds: int = 10):
    last_error = None
    for attempt in range(1, retries + 1):
        try:
            return endpoint_func()
        except CricketApiError as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(delay_seconds)
    raise last_error


if __name__ == "__main__":
    saved_path = fetch_with_retry(fetch_current_matches_snapshot)
    print(f"Saved API snapshot: {saved_path}")
