class MentalFatigueRules:
    """
    Expert system rules for detecting high fatigue risks.
    """
    
    @staticmethod
    def check_fatigue_rules(features):
        """
        Returns a list of fired rules explaining WHY fatigue is high.
        """
        reasons = []
        
        # Rule 1: Extended shift with high load
        if features['shift_duration_hours'] > 6 and features['velocity_alerts_per_hr'] > 30:
            reasons.append("High alert volume (>30/hr) after 6+ hours on shift.")
            
        # Rule 2: Rapid Context Switching
        if features['context_switch_ratio'] > 0.7:
            reasons.append("Excessive context switching (switching on >70% of alerts).")
            
        # Rule 3: Error Rate Spike
        if features['recent_error_rate'] > 0.10:
            reasons.append("Recent decision error rate exceeds 10%.")
            
        # Rule 4: Response Time Drift
        # Assuming baseline is ~120s
        if features['avg_response_time_sec'] > 300:
            reasons.append("Average response time has drifted > 5 minutes.")
            
        return reasons
