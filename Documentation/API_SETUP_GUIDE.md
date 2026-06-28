# API Setup Guide

This guide explains APIs from zero and gives you your first cricket API setup task.

## 1. What Is An API?

An API is a doorway that lets one software system request data from another software system.

Example:

Your Python code can ask a cricket data website:

```text
Give me today's live matches.
```

The API replies with structured data, usually JSON.

## 2. What Is REST?

REST is a common style for web APIs.

A REST API usually gives you URLs called endpoints.

Example endpoint:

```text
https://api.example.com/currentMatches
```

Your code sends a request to that URL and receives a response.

## 3. What Is JSON?

JSON is a data format that looks like Python dictionaries and lists.

Example:

```json
{
  "team": "Mumbai Indians",
  "runs": 182,
  "wickets": 6
}
```

Python can convert JSON into dictionaries so we can analyze it.

## 4. HTTP Methods

For this project, start with:

- `GET`: Ask the API for data.
- `POST`: Send data to the API.

Most cricket data work begins with `GET`.

## 5. API Keys

An API key is like a password for an API.

Never paste your real API key into:

- GitHub
- README files
- screenshots
- public notebooks

Store it in:

```text
.env
```

Use `.env.example` as a template.

## 6. Rate Limits

Many APIs limit how many requests you can send per minute or per day.

Beginner meaning:

If you refresh live scores too often, the API may block or reject your requests.

For this project, we will start with a safe refresh interval, such as every 5 minutes.

## 7. Recommended Beginner API

Start with CricketData/CricAPI:

```text
https://cricketdata.org/
https://www.cricapi.com/
```

Why this is a good first choice:

- It is cricket-specific.
- It has a beginner-friendly API-key workflow.
- It supports current matches and score data.
- It is easier to test before moving to enterprise providers.

Other APIs to evaluate later:

- Sportmonks Cricket API: `https://www.sportmonks.com/cricket-api/`
- Roanuz Cricket API: `https://www.cricketapi.com/`
- RapidAPI cricket APIs: `https://rapidapi.com/collection/cricket-api`

## 8. Register For An API Key

1. Open `https://cricketdata.org/`.
2. Click Sign Up or Login.
3. Create an account.
4. Go to your dashboard.
5. Find or generate your API key.
6. Copy the key.

Now create a private `.env` file in the project folder.

Use `.env.example` as the format:

```text
CRICKET_API_KEY=your_real_key_here
CRICKET_API_BASE_URL=https://api.cricapi.com/v1
```

## 9. Test In Postman

1. Open Postman.
2. Click New.
3. Select HTTP Request.
4. Choose method `GET`.
5. Paste the endpoint from your API documentation.
6. Add the API key according to the provider instructions.
7. Click Send.
8. Confirm that JSON data appears.

Do not worry if the exact endpoint differs. API providers change documentation over time, so always follow the current provider documentation.

## 10. Common API Errors

- `401 Unauthorized`: API key is missing or wrong.
- `403 Forbidden`: Your plan may not allow that endpoint.
- `404 Not Found`: URL is wrong.
- `429 Too Many Requests`: You hit the rate limit.
- `500 Server Error`: API provider has a server issue.

## 11. What We Will Build Later

Later modules will create:

- live match score ingestion
- live scorecard ingestion
- current run rate calculation
- required run rate calculation
- live partnership tracking
- live win probability
- points table refresh
- API error logging
- scheduled refresh jobs

For Step 1, your only job is account setup and one successful Postman response.
