import pandas as pd
import numpy as np

class ResponseTimeAnalyzer:
    """
    Analyzes analyst response times to detect drifts indicative of fatigue.
    """
    def __init__(self, window_size=10):
        self.window_size = window_size

    def calculate_rolling_metrics(self, df):
        """
        Calculates rolling mean and standard deviation of response times.
        df should have 'response_time_sec' and be sorted by time.
        """
        if df.empty:
            return df
        
        df = df.copy()
        df['rolling_avg_rt'] = df['response_time_sec'].rolling(window=self.window_size, min_periods=1).mean()
        df['rolling_std_rt'] = df['response_time_sec'].rolling(window=self.window_size, min_periods=1).std().fillna(0)
        return df

    def detect_drift(self, df, baseline_rt):
        """
        Detects significant drift from baseline response time.
        """
        if df.empty:
            return 0.0
            
        current_avg = df['rolling_avg_rt'].iloc[-1]
        drift_ratio = (current_avg - baseline_rt) / baseline_rt
        return max(0.0, drift_ratio)
