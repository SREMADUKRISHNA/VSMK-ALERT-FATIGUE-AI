import numpy as np

class CognitiveLoadIndex:
    """
    Mathematically models the Cognitive Load Index (CLI) (0-100).
    Formula: CLI = w1*Volume + w2*Complexity + w3*Switching + w4*TimePenalty
    """
    def __init__(self):
        # Weights derived from "simulated" research calibration
        self.w_vol = 0.35
        self.w_switch = 0.25
        self.w_time = 0.20
        self.w_err = 0.20
        
    def compute_cli(self, features):
        """
        Computes CLI score based on feature vector.
        """
        # Normalize inputs roughly to 0-100 scale
        
        # Volume: Cap at 60 alerts/hr = 100% load
        vol_score = min(features['velocity_alerts_per_hr'] / 60.0 * 100, 100)
        
        # Switching: Ratio 0-1 becomes 0-100
        switch_score = features['context_switch_ratio'] * 100
        
        # Time: Cap at 10 hours = 100 load impact
        time_score = min(features['shift_duration_hours'] / 10.0 * 100, 100)
        
        # Error: Cap at 20% error rate = 100 stress indicator
        err_score = min(features['recent_error_rate'] / 0.20 * 100, 100)
        
        # Weighted Sum
        cli = (self.w_vol * vol_score) + \
              (self.w_switch * switch_score) + \
              (self.w_time * time_score) + \
              (self.w_err * err_score)
              
        return round(cli, 2)
