import pandas as pd

class DecisionErrorAnalyzer:
    """
    Analyzes decision quality to detect fatigue-induced errors.
    """
    def __init__(self, window_size=20):
        self.window_size = window_size

    def calculate_error_rate(self, df):
        """
        Calculates rolling error rate.
        df should have 'is_error' column (0 or 1).
        """
        if df.empty:
            return 0.0
            
        # Calculate rolling sum of errors / window size
        rolling_errors = df['is_error'].rolling(window=self.window_size, min_periods=1).mean()
        current_error_rate = rolling_errors.iloc[-1]
        return current_error_rate

    def analyze_error_types(self, df):
        """
        Returns breakdown of recent error types.
        """
        if df.empty:
            return {}
            
        recent_df = df.tail(self.window_size)
        error_counts = recent_df[recent_df['is_error'] == 1]['decision_outcome'].value_counts().to_dict()
        return error_counts
