from fastapi.testclient import TestClient
from api.main import app
import unittest

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_root(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_ingest_and_analyze(self):
        # Ingest
        auth = ("admin", "admin")
        alert_data = {
            "id": "TEST-001",
            "timestamp": "2023-01-01T12:00:00",
            "type": "Phishing",
            "severity": "High",
            "analyst_id": "TEST_ANALYST"
        }
        res = self.client.post("/ingest", json=alert_data, auth=auth)
        self.assertEqual(res.status_code, 200)
        
        # Analyze
        req = {"analyst_id": "TEST_ANALYST"}
        res_an = self.client.post("/analyze/fatigue", json=req, auth=auth)
        self.assertEqual(res_an.status_code, 200)
        data = res_an.json()
        self.assertIn("cli_score", data)

if __name__ == '__main__':
    unittest.main()
