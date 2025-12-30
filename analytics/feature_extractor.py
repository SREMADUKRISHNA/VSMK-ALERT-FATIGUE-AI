import pandas as pd
from analytics.response_time_analysis import ResponseTimeAnalyzer
from analytics.decision_error_analysis import DecisionErrorAnalyzer
from analytics.alert_volume_analysis import AlertVolumeAnalyzer

class FeatureExtractor:
    """
    Unified feature extractor for the Cognitive Engine.
    """
    def __init__(self):
        self.rt_analyzer = ResponseTimeAnalyzer()
        self.err_analyzer = DecisionErrorAnalyzer()
        self.vol_analyzer = AlertVolumeAnalyzer()

    def extract_features(self, analyst_df, current_timestamp=None):
        """
        Extracts a feature dictionary for a specific point in time (or latest).
        """
        if analyst_df.empty:
            return None
            
        # Ensure sorted
        df = analyst_df.sort_values('timestamp')
        
        # Calculate derived metrics
        df = self.rt_analyzer.calculate_rolling_metrics(df)
        
        # Get latest state
        latest = df.iloc[-1]
        
        # Velocity
        velocity = self.vol_analyzer.calculate_velocity(df)
        
        # Error Rate
        error_rate = self.err_analyzer.calculate_error_rate(df)
        
        # Context Switches (Ratio in last 10)
        recent_switches = df['context_switch'].tail(10).mean()
        
        features = {
            "analyst_id": latest['analyst_id'],
            "timestamp": latest['timestamp'],
            "velocity_alerts_per_hr": velocity,
            "avg_response_time_sec": latest.get('rolling_avg_rt', 0),
            "response_time_std": latest.get('rolling_std_rt', 0),
            "recent_error_rate": error_rate,
            "context_switch_ratio": recent_switches,
            "shift_duration_hours": (latest['timestamp'] - df.iloc[0]['timestamp']).total_seconds() / 3600.0
        }
        
        return features
