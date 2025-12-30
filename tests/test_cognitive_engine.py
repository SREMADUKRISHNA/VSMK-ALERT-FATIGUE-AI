import unittest
from cognitive_engine.cognitive_load_index import CognitiveLoadIndex
from cognitive_engine.context_switch_penalty import ContextSwitchPenalty

class TestCognitiveEngine(unittest.TestCase):
    
    def test_cli_calculation(self):
        cli = CognitiveLoadIndex()
        # High load features
        features = {
            'velocity_alerts_per_hr': 60, # 100% vol score
            'context_switch_ratio': 1.0, # 100% switch score
            'shift_duration_hours': 10, # 100% time score
            'recent_error_rate': 0.20 # 100% error score
        }
        score = cli.compute_cli(features)
        self.assertAlmostEqual(score, 100.0, delta=1.0)
        
        # Low load
        features_low = {
            'velocity_alerts_per_hr': 0, 
            'context_switch_ratio': 0, 
            'shift_duration_hours': 0, 
            'recent_error_rate': 0
        }
        score_low = cli.compute_cli(features_low)
        self.assertEqual(score_low, 0.0)

    def test_context_penalty(self):
        csp = ContextSwitchPenalty()
        p1 = csp.calculate_penalty("Phishing", "Phishing")
        self.assertEqual(p1, 0.0) # No switch
        
        p2 = csp.calculate_penalty("Malware", "Phishing")
        self.assertGreater(p2, 0.0) # Switch penalty

if __name__ == '__main__':
    unittest.main()
