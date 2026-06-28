# API Documentation

## Purpose

The API module adds live cricket intelligence to the historical IPL analytics platform.

## Files

| File | Purpose |
|---|---|
| `Python_Scripts/api_client.py` | Reusable API client |
| `ETL/refresh_live_data.py` | Scheduled live data refresh |
| `Data_API` | Stores raw API snapshots |
| `Logs/live_api_refresh.log` | Stores refresh status and errors |

## Configuration

Create a `.env` file:

```text
CRICKET_API_KEY=your_real_key_here
CRICKET_API_BASE_URL=https://api.cricapi.com/v1
```

## Current Endpoints

The current client includes:

- `currentMatches`
- `match_scorecard`

Provider endpoint names can change. Always compare with the current provider documentation.

## Error Handling

The API client handles:

- missing API key
- unauthorized key
- rate limits
- HTTP failures
- non-JSON responses

## Refresh Strategy

Default live refresh interval:

```text
5 minutes
```

Why not every second?

Cricket APIs often have request limits. Enterprise systems protect API quota and avoid unnecessary calls.

## Data Storage Strategy

Live API responses are first saved as raw JSON snapshots.

This gives auditability:

- You can inspect exactly what the API returned.
- You can replay parsing later.
- You do not lose raw live data when transformation logic changes.
