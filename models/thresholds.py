class DynamicThresholds:
    """
    Manages thresholds that adapt to the team's baseline.
    """
    def __init__(self):
        self.baseline_response_time = 120 # Default
        self.baseline_error_rate = 0.02
        
    def update_baselines(self, recent_data_df):
        """
        Updates baselines based on recent successful shift data.
        """
        if recent_data_df.empty:
            return
            
        # Only consider "fresh" hours (first 2 hours of shift) for baseline
        # Simplified here to just take median
        self.baseline_response_time = recent_data_df['response_time_sec'].median()
        self.baseline_error_rate = recent_data_df['is_error'].mean()
        
    def get_thresholds(self):
        return {
            "response_time_warn": self.baseline_response_time * 1.5,
            "response_time_crit": self.baseline_response_time * 3.0,
            "error_rate_crit": max(0.05, self.baseline_error_rate * 2)
        }
