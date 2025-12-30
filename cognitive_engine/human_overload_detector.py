from cognitive_engine.cognitive_load_index import CognitiveLoadIndex
from cognitive_engine.mental_fatigue_rules import MentalFatigueRules

class HumanOverloadDetector:
    """
    Main entry point for detecting analyst overload.
    Combines mathematical CLI score with heuristic rules.
    """
    def __init__(self):
        self.cli_model = CognitiveLoadIndex()
        self.rules_engine = MentalFatigueRules()
        
    def analyze_fatigue(self, features):
        """
        Returns a comprehensive fatigue report.
        """
        # 1. Compute CLI
        cli_score = self.cli_model.compute_cli(features)
        
        # 2. Check Rules
        active_rules = self.rules_engine.check_fatigue_rules(features)
        
        # 3. Determine Status
        status = "Normal"
        if cli_score >= 85:
            status = "CRITICAL_OVERLOAD"
        elif cli_score >= 70:
            status = "HIGH_FATIGUE"
        elif cli_score >= 50:
            status = "MODERATE_LOAD"
            
        result = {
            "analyst_id": features['analyst_id'],
            "cli_score": cli_score,
            "status": status,
            "risk_factors": active_rules,
            "metrics": features
        }
        
        return result
