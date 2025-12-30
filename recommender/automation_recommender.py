from recommender.recommendation_explainer import RecommendationExplainer

class AutomationRecommender:
    """
    Suggests automation workflows when human error probability is high.
    """
    def get_recommendations(self, fatigue_status, experience_level=3):
        recs = []
        
        # Adjust thresholds based on experience
        # Junior (1-2): Lower tolerance
        # Senior (4-5): Higher tolerance
        base_threshold = 75
        if experience_level <= 2:
            base_threshold = 60
        elif experience_level >= 4:
            base_threshold = 85
            
        if fatigue_status['cli_score'] > base_threshold:
            action = "ENABLE_AUTO_PHISHING_TRIAGE"
            if experience_level >= 4:
                action = "DELEGATE_TIER_1_ALERTS" # Seniors get delegation
            
            recs.append({
                "action": action,
                "type": "AUTOMATION",
                "explanation": RecommendationExplainer.explain("AUTOMATE_REPETITIVE", {"error_rate": int(fatigue_status['metrics']['recent_error_rate']*100)})
            })
            
        if fatigue_status['metrics']['context_switch_ratio'] > 0.6:
            recs.append({
                "action": "BATCH_SIMILAR_ALERTS",
                "type": "WORKFLOW_ADJUSTMENT",
                "explanation": "High context switching detected. Batching similar alerts is recommended."
            })
            
        # Experience specific recs
        if experience_level <= 2 and fatigue_status['cli_score'] > 50:
             recs.append({
                "action": "ENABLE_MENTOR_SHADOWING",
                "type": "TRAINING",
                "explanation": "Junior analyst showing signs of stress. Recommend pairing with senior."
            })
            
        return recs
