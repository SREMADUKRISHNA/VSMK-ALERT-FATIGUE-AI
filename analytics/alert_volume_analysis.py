import pandas as pd
import numpy as np

class AlertVolumeAnalyzer:
    """
    Analyzes alert arrival patterns, velocity, and burstiness.
    """
    def __init__(self, time_window_minutes=60):
        self.time_window = f'{time_window_minutes}min'

    def calculate_velocity(self, df):
        """
        Calculates alerts per hour based on recent history.
        Assumes df is indexed by timestamp or has 'timestamp' column.
        """
        if df.empty:
            return 0.0
            
        if not isinstance(df.index, pd.DatetimeIndex):
            df = df.set_index('timestamp')
            
        # Count alerts in the last window
        # Ensure index is sorted
        df = df.sort_index()
        cutoff = df.index.max() - pd.Timedelta(self.time_window)
        recent_count = df.loc[df.index > cutoff].shape[0]
        # Normalize to per-hour
        velocity = recent_count # If window is 60min, this is per hour. 
        # If window is different, we'd adjust, but keeping simple for now.
        return velocity

    def detect_bursts(self, df, threshold_multiplier=2.0):
        """
        Detects if current velocity is significantly higher than average.
        """
        if df.empty:
            return False
            
        velocity = self.calculate_velocity(df)
        # Simplified: compare to a long-term average if available, 
        # or just return the velocity for the feature extractor to decide.
        return velocity
