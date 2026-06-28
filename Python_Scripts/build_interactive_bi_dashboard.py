from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_DIR = PROJECT_ROOT / "Data_Cleaned"
OUTPUT_DIR = PROJECT_ROOT / "PowerBI_Dashboard"
OUTPUT_HTML = OUTPUT_DIR / "Interactive_IPL_BI_Dashboard.html"
OUTPUT_EXCEL = OUTPUT_DIR / "IPL_BI_Dashboard_Data.xlsx"


def build_dashboard() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    team = pd.read_csv(CLEAN_DIR / "team_summary.csv")
    batting = pd.read_csv(CLEAN_DIR / "batting_player_scores.csv")
    bowling = pd.read_csv(CLEAN_DIR / "bowling_player_scores.csv")
    phase = pd.read_csv(CLEAN_DIR / "phase_summary.csv")
    matches = pd.read_csv(CLEAN_DIR / "matches.csv")

    top_team = team.sort_values("win_rate", ascending=False).head(10)
    top_batters = batting.sort_values("player_performance_score", ascending=False).head(15)
    top_bowlers = bowling.sort_values("bowler_performance_score", ascending=False).head(15)
    phase_top = phase.sort_values("run_rate", ascending=False).head(20)

    fig = make_subplots(
        rows=3,
        cols=2,
        subplot_titles=[
            "Team Win Rate",
            "Top Batter Performance Scores",
            "Top Bowler Performance Scores",
            "Phase Run Rate Leaders",
            "Matches by Season",
            "Executive KPI Summary",
        ],
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "indicator"}],
        ],
        vertical_spacing=0.12,
    )

    fig.add_trace(
        go.Bar(x=top_team["team"], y=top_team["win_rate"], marker_color="#2563eb", name="Win Rate"),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=top_batters["player"],
            y=top_batters["player_performance_score"],
            marker_color="#16a34a",
            name="Batter Score",
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(
            x=top_bowlers["player"],
            y=top_bowlers["bowler_performance_score"],
            marker_color="#dc2626",
            name="Bowler Score",
        ),
        row=2,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=phase_top["batting_team"] + " - " + phase_top["phase"],
            y=phase_top["run_rate"],
            marker_color="#9333ea",
            name="Run Rate",
        ),
        row=2,
        col=2,
    )

    season_counts = matches.groupby("season", as_index=False)["match_id"].count()
    fig.add_trace(
        go.Bar(x=season_counts["season"], y=season_counts["match_id"], marker_color="#f59e0b", name="Matches"),
        row=3,
        col=1,
    )
    fig.add_trace(
        go.Indicator(
            mode="number+delta",
            value=len(matches),
            title={"text": "Total IPL Matches"},
            delta={"reference": 1000},
        ),
        row=3,
        col=2,
    )

    fig.update_layout(
        title="IPL Intelligence Hub - Interactive BI Dashboard",
        height=1400,
        template="plotly_white",
        showlegend=False,
    )
    fig.update_xaxes(tickangle=35)

    html = fig.to_html(full_html=True, include_plotlyjs="cdn")
    OUTPUT_HTML.write_text(html, encoding="utf-8")

    with pd.ExcelWriter(OUTPUT_EXCEL, engine="openpyxl") as writer:
        team.to_excel(writer, sheet_name="Team Summary", index=False)
        top_batters.to_excel(writer, sheet_name="Top Batters", index=False)
        top_bowlers.to_excel(writer, sheet_name="Top Bowlers", index=False)
        phase.to_excel(writer, sheet_name="Phase Summary", index=False)
        matches.to_excel(writer, sheet_name="Matches", index=False)

    print(f"Dashboard HTML: {OUTPUT_HTML}")
    print(f"Dashboard Excel data: {OUTPUT_EXCEL}")


if __name__ == "__main__":
    build_dashboard()
