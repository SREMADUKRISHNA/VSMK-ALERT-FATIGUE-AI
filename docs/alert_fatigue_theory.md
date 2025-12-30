# Alert Fatigue Theory & Research

## The Problem
"Alert Fatigue" is not just "too many alerts". It is a physiological and psychological phenomenon where the brain desensitizes to stimuli after repeated exposure.

## Key Mechanisms Modeled

### 1. Decision Fatigue
As the number of decisions increases, the quality of decisions decreases. The brain looks for shortcuts (heuristics), leading to:
- **False Negatives:** Ignoring real threats ("The Boy Who Cried Wolf").
- **rubber-stamping:** Clicking "False Positive" on everything to clear the queue.

### 2. Context Switching Cost
Every time an analyst switches from one attack type (e.g., Phishing) to another (e.g., SQL Injection), there is a "re-calibration" time. Frequent switching destroys flow state and increases error rates by up to 40%.

### 3. Vigilance Decrement
Sustained attention cannot be maintained indefinitely. Research (Mackworth Clock Test) shows vigilance drops significantly after 30-45 minutes of monotonous monitoring.

## Our Solution
We model these specific human limitations rather than just counting logs. By tracking **Response Time Drift** and **Context Switching**, we detect the *onset* of fatigue before errors occur.
