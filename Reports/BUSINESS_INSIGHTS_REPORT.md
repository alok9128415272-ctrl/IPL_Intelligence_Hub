# Business Insights Report

## Project Problem

IPL teams have a large amount of match and ball-by-ball data, but decision makers need a structured analytics system that converts raw data into strategy, player intelligence, and match-winning insights.

## Solution Built

IPL Intelligence Hub is an end-to-end analytics project using:

- Python for data engineering, player scoring, and machine learning
- MySQL for business analysis
- Power BI/Tableau for executive dashboards
- Business reporting for decision support

## Data Used

The project uses open IPL ball-by-ball data from Cricsheet.

Generated cleaned datasets:

- 1,243 matches
- 295,732 deliveries
- 738 batting players
- 577 bowling players
- Team, venue, phase, and ML-ready datasets

## Player Performance Score

The batting score is calculated using:

- Runs
- Strike rate
- Average runs
- Consistency
- Impact innings rate

Top batting impact players from the current scoring model include:

- V Kohli
- DA Warner
- RG Sharma
- KL Rahul
- S Dhawan
- CH Gayle
- AB de Villiers
- Shubman Gill
- JC Buttler
- SK Raina

## Bowler Performance Score

The bowling score is calculated using:

- Wickets
- Economy
- Bowling average
- Bowling strike rate
- Death-over wicket rate

Top bowling impact players from the current scoring model include:

- YS Chahal
- B Kumar
- SP Narine
- JJ Bumrah
- PP Chawla
- DJ Bravo
- Rashid Khan
- SL Malinga
- R Ashwin
- A Mishra

## Team Strategy Insights

The project supports these decisions:

- Which team performs best in powerplay, middle overs, and death overs
- Which venues are high-scoring
- Which teams are more dependent on toss advantage
- Which players are high-impact versus merely high-volume
- Which bowlers are useful in pressure overs

## Machine Learning Result

A beginner-friendly baseline match prediction model was created using:

- Team
- Opponent
- Venue
- Toss decision
- Toss result
- Historical team win rate
- Historical opponent win rate

Model output:

- Winning probability
- Accuracy report
- ROC AUC report

Important business interpretation:

The baseline model is intentionally explainable. Real IPL prediction needs richer features such as playing XI, current player form, pitch type, weather, injuries, home advantage, and head-to-head matchups.

## Business Impact

This system can help teams:

- Shortlist auction targets
- Identify consistent performers
- Select pressure-over bowlers
- Compare venue strategy
- Study toss and innings decisions
- Estimate pre-match winning probability

## Recruiter Story

I created an end-to-end IPL analytics platform that transforms raw ball-by-ball data into clean analytical datasets, SQL business insights, player performance scores, machine learning prediction, and an executive dashboard plan. The project simulates how a sports analytics team would support coaches, analysts, and management with data-driven decision making.
