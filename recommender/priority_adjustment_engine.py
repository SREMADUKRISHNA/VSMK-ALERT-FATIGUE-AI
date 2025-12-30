class PriorityAdjustmentEngine:
    """
    Adjusts alert priorities dynamically to help fatigued analysts focus.
    """
    def adjust_priorities(self, fatigue_status, alert_queue):
        """
        Re-ranks the alert queue.
        """
        if fatigue_status['cli_score'] < 60:
            return alert_queue
            
        # If fatigued, strictly prioritize Critical/High.
        # Down-rank ambiguous alerts that require complex thinking but have low payoff.
        
        adjusted_queue = sorted(alert_queue, key=lambda x: self._get_fatigue_weight(x), reverse=True)
        return adjusted_queue
        
    def _get_fatigue_weight(self, alert):
        severity_map = {'Critical': 4, 'High': 3, 'Medium': 2, 'Low': 1}
        return severity_map.get(alert.get('severity', 'Low'), 1)
