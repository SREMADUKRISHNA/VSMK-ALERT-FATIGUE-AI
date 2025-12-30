# VSMK Alert Fatigue AI

**A Human-Centric Cognitive Load Detection System for SOCs**

> **Note:** This system does not just count alerts. It models the *human brain's* response to stress, context switching, and sustained vigilance.

## Features
- **Cognitive Load Index (CLI):** Real-time fatigue scoring (0-100).
- **Context Switch Penalty:** Detecting "thrashing" between task types.
- **Fatigue Forecasting:** Predicting errors before they happen.
- **Actionable Recommendations:** Auto-suppression, workflow adjustments, and break enforcement.

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate simulated data (for demo):
   ```bash
   python scripts/data_generator.py
   ```

## Usage

1. Start the API & Dashboard:
   ```bash
   python api/main.py
   ```

2. Access the Dashboard:
   Open `http://localhost:8000` in your browser.

3. Select an Analyst (e.g., `ANALYST_001`) and click "Analyze Fatigue".

## Project Structure
- `analytics/`: Behavioral analysis modules.
- `cognitive_engine/`: The core math/logic for fatigue.
- `recommender/`: AI suggestions engine.
- `models/`: ML models (Sklearn).
- `api/`: FastAPI backend.
- `dashboard/`: Frontend templates.

## Unique Value Proposition
Unlike SOAR tools that focus on *automation*, this tool focuses on the *human*. It acts as a "digital biological watch" for the SOC team, ensuring they stay in the optimal performance zone.
