# VSMK Cognitive Fatigue AI - System Architecture

## Overview
This system is designed to detect and mitigate SOC analyst fatigue using a hybrid approach of behavioral analytics and cognitive modeling. Unlike traditional SIEMs that count alerts, this system measures the *human cost* of processing those alerts.

## Core Components

### 1. Data Ingestion & Simulation
- **Source:** Raw logs or `scripts/data_generator.py`.
- **Flow:** Alerts -> API -> In-Memory Store -> DataFrame.

### 2. Analytics Layer (`analytics/`)
- **Velocity Analysis:** Tracks alert arrival rates and burst patterns.
- **Response Time Analysis:** Measures latency drift over time (a key indicator of fatigue).
- **Decision Error Analysis:** Monitors False Positive/Negative rates.
- **Feature Extractor:** Aggregates these into a unified `features` vector for the engine.

### 3. Cognitive Engine (`cognitive_engine/`)
- **Cognitive Load Index (CLI):** A mathematical model (0-100) combining volume, complexity, switching penalties, and time.
- **Context Switch Penalty:** Quantifies the mental tax of switching between alert types (e.g., Phishing -> DDoS).
- **Mental Fatigue Rules:** Heuristic expert system for "obvious" fatigue cases.

### 4. Recommender System (`recommender/`)
- **Actionable AI:** Doesn't just alert; suggests fixes.
- **Strategies:**
  - `SUPPRESS_LOW_PRIORITY`: Reduce noise when CLI > 90.
  - `AUTOMATE_REPETITIVE`: Suggest automation if error rate is high on simple tasks.
  - `PRIORITY_ADJUSTMENT`: Re-rank queue to show only critical items.

### 5. API & Dashboard
- **Backend:** FastAPI (Python).
- **Frontend:** Simple HTML/JS Dashboard.
- **Integration:** RESTful JSON API.

## Data Flow
1. **Event:** Alert arrives.
2. **Process:** Analytics updates rolling windows.
3. **Assess:** Cognitive Engine computes CLI.
4. **Decide:** Recommender checks for overload.
5. **Act:** API returns fatigue score + recommendations.
