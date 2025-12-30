class RecommendationExplainer:
    """
    Generates human-readable justifications for AI recommendations.
    """
    @staticmethod
    def explain(action_type, reason_data):
        if action_type == "SUPPRESS_LOW_PRIORITY":
            return f"Analyst CLI is {reason_data['cli_score']} (Critical). Suppressing {reason_data['suppressed_count']} low-priority alerts to prevent cognitive overload."
            
        if action_type == "AUTOMATE_REPETITIVE":
            return f"Detected high error rate ({reason_data['error_rate']}%) on repetitive tasks. Suggesting automation for 'Phishing' checks."
            
        if action_type == "FORCE_BREAK":
            return "Cognitive limits exceeded. Mandatory 15-minute break recommended to restore decision quality."
            
        return "No explanation available."
