from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_DIR = PROJECT_ROOT / "Data_Cleaned"
IMAGE_DIR = PROJECT_ROOT / "Images"


def save_bar_chart(df: pd.DataFrame, x: str, y: str, title: str, file_name: str) -> None:
    plt.figure(figsize=(12, 7))
    sns.barplot(data=df, x=x, y=y, hue=y, palette="viridis", legend=False)
    plt.title(title, fontsize=16, weight="bold")
    plt.xlabel("")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / file_name, dpi=180)
    plt.close()


def main() -> None:
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    batting = pd.read_csv(CLEAN_DIR / "batting_player_scores.csv")
    bowling = pd.read_csv(CLEAN_DIR / "bowling_player_scores.csv")
    teams = pd.read_csv(CLEAN_DIR / "team_summary.csv")
    phase = pd.read_csv(CLEAN_DIR / "phase_summary.csv")

    save_bar_chart(
        batting[batting["innings"] >= 20].head(15),
        "player_performance_score",
        "player",
        "Top IPL Batting Impact Players",
        "top_batting_impact_players.png",
    )

    save_bar_chart(
        bowling[bowling["balls"] >= 300].head(15),
        "bowler_performance_score",
        "player",
        "Top IPL Bowling Impact Players",
        "top_bowling_impact_players.png",
    )

    save_bar_chart(
        teams.sort_values("win_rate", ascending=False).head(12),
        "win_rate",
        "team",
        "Team Win Rate Comparison",
        "team_win_rate.png",
    )

    phase_pivot = phase.pivot_table(index="batting_team", columns="phase", values="run_rate", aggfunc="mean")
    plt.figure(figsize=(12, 8))
    sns.heatmap(phase_pivot, annot=True, fmt=".1f", cmap="YlGnBu")
    plt.title("Team Run Rate by Match Phase", fontsize=16, weight="bold")
    plt.xlabel("")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "team_phase_run_rate_heatmap.png", dpi=180)
    plt.close()

    print(f"Charts saved to {IMAGE_DIR}")


if __name__ == "__main__":
    main()
