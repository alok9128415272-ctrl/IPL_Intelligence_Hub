# Technical Report

## Project Title

IPL Intelligence Hub: Advanced Cricket Analytics, BI, and Decision Support System.

## Executive Summary

This project implements a portfolio-grade analytics platform for IPL decision support. It combines historical ball-by-ball data, live API-ready ingestion, data engineering, SQL warehousing, machine learning, dashboard planning, and business storytelling.

## Data Engineering

Historical match data is loaded from Cricsheet IPL JSON files. Python parses raw match metadata and delivery-level records into clean CSV tables.

Generated analytical outputs include:

- matches
- deliveries
- batting player scores
- bowling player scores
- team summaries
- venue summaries
- phase summaries
- machine learning training dataset

## Analytics Metrics

### Player Performance Score

Combines:

- total runs
- strike rate
- average runs
- consistency
- impact innings rate

### Bowler Performance Score

Combines:

- wickets
- economy
- bowling average
- bowling strike rate
- death-over wicket rate

## Machine Learning

The project trains and compares:

- Logistic Regression
- Decision Tree
- Random Forest

Evaluation metrics include:

- accuracy
- precision
- recall
- F1 score
- ROC AUC
- cross-validation ROC AUC

The best model is saved to `Saved_Models/win_probability_model.joblib`.

## SQL Layer

MySQL scripts create structured tables and business queries for:

- toss impact
- chase performance
- venue advantage
- player impact
- team phase performance
- head-to-head style analysis

## Live Data Layer

The API module is ready for real-time cricket data after adding an API key to `.env`.

Current capabilities:

- current match snapshot
- scorecard endpoint template
- scheduled refresh
- JSON snapshot storage
- logging
- API error handling

## BI Dashboard Design

The dashboard is designed as six pages:

1. Executive Overview
2. Player Intelligence
3. Team Strategy
4. Prediction Dashboard
5. Deep Analytics
6. Live Analytics

## Business Impact

This platform supports:

- player selection
- match strategy
- toss decision evaluation
- venue planning
- bowling phase decisions
- auction shortlisting
- broadcast storytelling
- management-level performance reporting
