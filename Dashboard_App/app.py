from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, State, dash_table, dcc, html

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Python_Scripts.fetch_cricbuzz_live import fetch_live_matches, save_flat_csv, save_snapshot
from Python_Scripts.predict_match_win_probability import predict_win_probability


CLEAN_DIR = PROJECT_ROOT / "Data_Cleaned"
DATA_API_DIR = PROJECT_ROOT / "Data_API"


def load_data() -> dict[str, pd.DataFrame]:
    data = {
        "matches": pd.read_csv(CLEAN_DIR / "matches.csv"),
        "deliveries": pd.read_csv(CLEAN_DIR / "deliveries.csv", low_memory=False),
        "team": pd.read_csv(CLEAN_DIR / "team_summary.csv"),
        "batting": pd.read_csv(CLEAN_DIR / "batting_player_scores.csv"),
        "bowling": pd.read_csv(CLEAN_DIR / "bowling_player_scores.csv"),
        "phase": pd.read_csv(CLEAN_DIR / "phase_summary.csv"),
    }
    live_path = DATA_API_DIR / "latest_live_matches.csv"
    data["live"] = pd.read_csv(live_path) if live_path.exists() else pd.DataFrame()
    return data


DATA = load_data()


def card(title: str, value: str, accent: str = "#2563eb") -> html.Div:
    return html.Div(
        [
            html.Div(title, className="card-title"),
            html.Div(value, className="card-value", style={"color": accent}),
        ],
        className="kpi-card",
    )


def dropdown_options(values) -> list[dict[str, str]]:
    return [{"label": str(value), "value": value} for value in sorted(pd.Series(values).dropna().unique())]


app = Dash(__name__, title="IPL Intelligence Hub")

app.layout = html.Div(
    [
        html.Div(
            [
                html.Div(
                    [
                        html.H1("IPL Intelligence Hub"),
                        html.P("Dynamic cricket analytics, live data, SQL-ready BI, and win probability intelligence."),
                    ],
                    className="brand",
                ),
                html.Div(
                    [
                        html.Button("Reload CSV Data", id="reload-data", n_clicks=0, className="btn secondary"),
                        html.Button("Fetch Live Cricket", id="fetch-live", n_clicks=0, className="btn primary"),
                    ],
                    className="top-actions",
                ),
            ],
            className="topbar",
        ),
        html.Div(id="status-line", className="status-line"),
        dcc.Tabs(
            id="tabs",
            value="executive",
            children=[
                dcc.Tab(label="Executive", value="executive"),
                dcc.Tab(label="Players", value="players"),
                dcc.Tab(label="Team Strategy", value="strategy"),
                dcc.Tab(label="Prediction", value="prediction"),
                dcc.Tab(label="Live", value="live"),
            ],
        ),
        html.Div(id="tab-content", className="content"),
    ],
    className="page",
)


@app.callback(
    Output("status-line", "children"),
    Input("reload-data", "n_clicks"),
    Input("fetch-live", "n_clicks"),
    prevent_initial_call=False,
)
def refresh_actions(reload_clicks, fetch_clicks):
    global DATA
    trigger = "ready"
    ctx = getattr(__import__("dash"), "ctx")
    if ctx.triggered_id == "fetch-live":
        matches = fetch_live_matches()
        save_snapshot(matches)
        save_flat_csv(matches)
        DATA = load_data()
        trigger = f"Fetched {len(matches)} live cricket records."
    elif ctx.triggered_id == "reload-data":
        DATA = load_data()
        trigger = "Reloaded CSV data from project folders."

    return f"{trigger} Historical matches: {len(DATA['matches']):,}. Deliveries: {len(DATA['deliveries']):,}."


@app.callback(Output("tab-content", "children"), Input("tabs", "value"))
def render_tab(tab):
    if tab == "executive":
        seasons = DATA["matches"]["season"]
        teams = pd.concat([DATA["matches"]["team_1"], DATA["matches"]["team_2"]])
        return html.Div(
            [
                html.Div(
                    [
                        html.Div([html.Label("Season"), dcc.Dropdown(dropdown_options(seasons), id="season-filter", multi=True)], className="filter"),
                        html.Div([html.Label("Team"), dcc.Dropdown(dropdown_options(teams), id="team-filter")], className="filter"),
                    ],
                    className="filters",
                ),
                html.Div(id="executive-kpis", className="kpi-grid"),
                html.Div(
                    [
                        dcc.Graph(id="team-win-chart", className="chart"),
                        dcc.Graph(id="season-chart", className="chart"),
                    ],
                    className="grid two",
                ),
            ]
        )

    if tab == "players":
        players = pd.concat([DATA["batting"]["player"], DATA["bowling"]["player"]])
        return html.Div(
            [
                html.Div(
                    [
                        html.Div([html.Label("Minimum Matches"), dcc.Slider(1, 100, 1, value=10, id="min-matches")], className="filter wide"),
                        html.Div([html.Label("Player Search"), dcc.Dropdown(dropdown_options(players), id="player-select")], className="filter"),
                    ],
                    className="filters",
                ),
                html.Div(
                    [
                        dcc.Graph(id="batting-chart", className="chart"),
                        dcc.Graph(id="bowling-chart", className="chart"),
                    ],
                    className="grid two",
                ),
                html.Div(id="player-profile"),
            ]
        )

    if tab == "strategy":
        return html.Div(
            [
                html.Div(
                    [
                        html.Div([html.Label("Team"), dcc.Dropdown(dropdown_options(DATA["phase"]["batting_team"]), id="strategy-team")], className="filter"),
                    ],
                    className="filters",
                ),
                html.Div(
                    [
                        dcc.Graph(id="phase-chart", className="chart"),
                        dcc.Graph(id="venue-chart", className="chart"),
                    ],
                    className="grid two",
                ),
            ]
        )

    if tab == "prediction":
        teams = dropdown_options(DATA["team"]["team"])
        venues = dropdown_options(DATA["matches"]["venue"])
        return html.Div(
            [
                html.Div(
                    [
                        html.Div([html.Label("Team"), dcc.Dropdown(teams, id="pred-team", value="Mumbai Indians")], className="filter"),
                        html.Div([html.Label("Opponent"), dcc.Dropdown(teams, id="pred-opponent", value="Chennai Super Kings")], className="filter"),
                        html.Div([html.Label("Venue"), dcc.Dropdown(venues, id="pred-venue")], className="filter"),
                        html.Div([html.Label("Toss Decision"), dcc.Dropdown(["bat", "field"], id="pred-toss-decision", value="field")], className="filter"),
                        html.Div([html.Label("Team Won Toss?"), dcc.RadioItems([0, 1], 1, id="pred-toss-win", inline=True)], className="filter compact"),
                        html.Button("Predict Win Probability", id="predict-btn", n_clicks=0, className="btn primary"),
                    ],
                    className="filters wrap",
                ),
                html.Div(id="prediction-result", className="prediction-card"),
            ]
        )

    live_cols = ["provider_match_id", "title", "url", "fetched_at_utc"]
    live_data = DATA["live"][live_cols].to_dict("records") if not DATA["live"].empty else []
    return html.Div(
        [
            html.Div(
                [
                    card("Live Records", f"{len(live_data):,}", "#16a34a"),
                    card("Source", "Cricbuzz public live scores", "#9333ea"),
                ],
                className="kpi-grid",
            ),
            dash_table.DataTable(
                id="live-table",
                data=live_data,
                columns=[{"name": col, "id": col} for col in live_cols],
                page_size=12,
                filter_action="native",
                sort_action="native",
                style_table={"overflowX": "auto"},
                style_cell={"fontFamily": "Segoe UI", "fontSize": 13, "padding": "8px", "textAlign": "left"},
                style_header={"fontWeight": "700", "background": "#eef2ff"},
            ),
        ]
    )


@app.callback(
    Output("executive-kpis", "children"),
    Output("team-win-chart", "figure"),
    Output("season-chart", "figure"),
    Input("season-filter", "value"),
    Input("team-filter", "value"),
)
def update_executive(seasons, team):
    matches = DATA["matches"].copy()
    if seasons:
        matches = matches[matches["season"].isin(seasons)]
    if team:
        matches = matches[(matches["team_1"] == team) | (matches["team_2"] == team)]

    team_summary = DATA["team"].sort_values("win_rate", ascending=False).head(12)
    fig_team = px.bar(team_summary, x="team", y="win_rate", title="Team Win Rate", color="win_rate", color_continuous_scale="Blues")
    fig_season = px.histogram(matches, x="season", title="Matches by Season", color_discrete_sequence=["#f59e0b"])

    kpis = [
        card("Matches", f"{len(matches):,}"),
        card("Teams", f"{DATA['team']['team'].nunique():,}", "#16a34a"),
        card("Deliveries", f"{len(DATA['deliveries']):,}", "#dc2626"),
        card("Live Records", f"{len(DATA['live']):,}", "#9333ea"),
    ]
    return kpis, fig_team, fig_season


@app.callback(
    Output("batting-chart", "figure"),
    Output("bowling-chart", "figure"),
    Output("player-profile", "children"),
    Input("min-matches", "value"),
    Input("player-select", "value"),
)
def update_players(min_matches, player):
    bat = DATA["batting"][DATA["batting"]["matches"] >= min_matches].sort_values("player_performance_score", ascending=False).head(15)
    bowl = DATA["bowling"][DATA["bowling"]["matches"] >= min_matches].sort_values("bowler_performance_score", ascending=False).head(15)
    fig_bat = px.bar(bat, x="player", y="player_performance_score", title="Dynamic Batter Ranking", color="player_performance_score", color_continuous_scale="Greens")
    fig_bowl = px.bar(bowl, x="player", y="bowler_performance_score", title="Dynamic Bowler Ranking", color="bowler_performance_score", color_continuous_scale="Reds")

    if not player:
        profile = html.Div("Select a player to view profile.", className="empty")
    else:
        bat_row = DATA["batting"][DATA["batting"]["player"] == player]
        bowl_row = DATA["bowling"][DATA["bowling"]["player"] == player]
        cells = [card("Player", player, "#111827")]
        if not bat_row.empty:
            row = bat_row.iloc[0]
            cells += [card("Runs", f"{int(row['runs']):,}"), card("Strike Rate", f"{row['strike_rate']:.2f}"), card("Batting Score", f"{row['player_performance_score']:.2f}")]
        if not bowl_row.empty:
            row = bowl_row.iloc[0]
            cells += [card("Wickets", f"{int(row['wickets']):,}", "#dc2626"), card("Economy", f"{row['economy']:.2f}", "#dc2626"), card("Bowling Score", f"{row['bowler_performance_score']:.2f}", "#dc2626")]
        profile = html.Div(cells, className="kpi-grid")
    return fig_bat, fig_bowl, profile


@app.callback(
    Output("phase-chart", "figure"),
    Output("venue-chart", "figure"),
    Input("strategy-team", "value"),
)
def update_strategy(team):
    phase = DATA["phase"].copy()
    if team:
        phase = phase[phase["batting_team"] == team]
    fig_phase = px.bar(phase, x="phase", y="run_rate", color="batting_team", barmode="group", title="Phase Run Rate by Team")

    matches = DATA["matches"].copy()
    if team:
        matches = matches[(matches["team_1"] == team) | (matches["team_2"] == team)]
    venue = matches.groupby("venue", as_index=False)["match_id"].count().sort_values("match_id", ascending=False).head(15)
    fig_venue = px.bar(venue, x="venue", y="match_id", title="Venue Match Volume", color="match_id", color_continuous_scale="Purples")
    return fig_phase, fig_venue


@app.callback(Output("prediction-result", "children"), Input("predict-btn", "n_clicks"), State("pred-team", "value"), State("pred-opponent", "value"), State("pred-venue", "value"), State("pred-toss-decision", "value"), State("pred-toss-win", "value"))
def run_prediction(n_clicks, team, opponent, venue, toss_decision, toss_win):
    if not n_clicks:
        return "Choose inputs and click Predict Win Probability."

    team_row = DATA["team"][DATA["team"]["team"] == team]
    opp_row = DATA["team"][DATA["team"]["team"] == opponent]
    team_rate = float(team_row["win_rate"].iloc[0] / 100) if not team_row.empty else 0.5
    opp_rate = float(opp_row["win_rate"].iloc[0] / 100) if not opp_row.empty else 0.5
    probability = predict_win_probability(team, opponent, venue or "", toss_decision, int(toss_win), team_rate, opp_rate)
    return html.Div(
        [
            html.Div("Predicted Win Probability", className="card-title"),
            html.Div(f"{probability:.1%}", className="prediction-value"),
            html.Div(f"{team} vs {opponent} at {venue}", className="prediction-subtitle"),
        ]
    )


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
