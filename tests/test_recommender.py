import unittest
from recommender.alert_suppression_engine import AlertSuppressionEngine

class TestRecommender(unittest.TestCase):
    
    def test_suppression_logic(self):
        engine = AlertSuppressionEngine()
        
        # Critical fatigue
        fatigue_status = {'cli_score': 95}
        alerts = [
            {'id': '1', 'severity': 'Low'},
            {'id': '2', 'severity': 'Medium'},
            {'id': '3', 'severity': 'Critical'}
        ]
        
        suppressed = engine.recommend_suppression(fatigue_status, alerts)
        self.assertIn('1', suppressed) # Low should be suppressed
        self.assertIn('2', suppressed) # Medium should be suppressed at 95 CLI
        self.assertNotIn('3', suppressed) # Critical never suppressed

if __name__ == '__main__':
    unittest.main()
