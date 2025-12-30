# Cognitive Load Index (CLI) Model

## Theory
The CLI attempts to quantify the percentage of utilized cognitive capacity of an analyst. It is based on the **Cognitive Load Theory (CLT)** which divides load into:
1. **Intrinsic Load:** Difficulty of the task itself.
2. **Extraneous Load:** Distractions, context switching, poor UI.
3. **Germane Load:** Effort to learn (not modeled here).

## Mathematical Formula

```
CLI = (w_vol * V) + (w_switch * S) + (w_time * T) + (w_err * E)
```

Where:
- **V (Volume):** Alerts per hour normalized (0-100).
- **S (Switching):** Context switch ratio (0-100).
- **T (Time):** Hours on shift (linear degradation).
- **E (Error):** Recent error rate (exponential impact).

## Weights (Current Config)
- **Volume:** 0.35
- **Switching:** 0.25 (High penalty for "context thrashing")
- **Time:** 0.20
- **Error:** 0.20 (Lagging indicator)

## Thresholds
- **0-50:** Normal Load. Optimal performance.
- **50-70:** Moderate Load. Attention narrows.
- **70-85:** High Fatigue. Decision quality degrades.
- **85-100:** Critical Overload. Imminent failure / burnout.
