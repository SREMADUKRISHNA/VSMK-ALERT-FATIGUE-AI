class AlertSuppressionEngine:
    """
    Decides which alerts to suppress based on current fatigue levels.
    """
    def recommend_suppression(self, fatigue_status, incoming_alerts):
        """
        Returns list of alert IDs to suppress.
        """
        if fatigue_status['cli_score'] < 70:
            return []
            
        suppress_list = []
        for alert in incoming_alerts:
            if alert['severity'] == 'Low':
                suppress_list.append(alert['id'])
            elif fatigue_status['cli_score'] > 90 and alert['severity'] == 'Medium':
                suppress_list.append(alert['id'])
                
        return suppress_list
