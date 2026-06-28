from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = PROJECT_ROOT / "Saved_Models" / "win_probability_model.joblib"


def predict_win_probability(
    team: str,
    opponent: str,
    venue: str,
    toss_decision: str,
    team_toss_win: int,
    team_historical_win_rate: float,
    opponent_historical_win_rate: float,
) -> float:
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Model file not found. Run ML_Models/train_win_probability_models.py first.")

    model = joblib.load(MODEL_PATH)
    sample = pd.DataFrame(
        [
            {
                "team": team,
                "opponent": opponent,
                "venue": venue,
                "toss_decision": toss_decision,
                "team_toss_win": team_toss_win,
                "team_historical_win_rate": team_historical_win_rate,
                "opponent_historical_win_rate": opponent_historical_win_rate,
            }
        ]
    )
    return float(model.predict_proba(sample)[0, 1])


if __name__ == "__main__":
    probability = predict_win_probability(
        team="Mumbai Indians",
        opponent="Chennai Super Kings",
        venue="Wankhede Stadium",
        toss_decision="field",
        team_toss_win=1,
        team_historical_win_rate=0.56,
        opponent_historical_win_rate=0.54,
    )
    print(f"Predicted win probability: {probability:.1%}")
