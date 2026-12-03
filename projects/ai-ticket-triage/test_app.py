import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from app import create_app

class APITests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.client = TestClient(create_app(Path(self.tmp.name) / "test.db"))
        self.addCleanup(self.client.close)

    def test_health(self):
        self.assertEqual(self.client.get("/health").json(), {"status": "ok"})

    def test_billing_and_persistence(self):
        response = self.client.post("/triage", json={"text": "duplicate charge on invoice"})
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["label"], "billing")
        self.assertEqual(data["route"], "billing")
        self.assertEqual(self.client.get("/triage/" + data["id"]).json(), data)

    def test_unseen_text_abstains(self):
        result = self.client.post("/triage", json={"text": "flamingo quasar bluegrass"})
        self.assertEqual(result.json()["route"], "manual_review")

    def test_short_whitespace_and_missing_record(self):
        self.assertEqual(self.client.post("/triage", json={"text": "         "}).status_code, 422)
        self.assertEqual(self.client.post("/triage", json={"text": "   x"}).status_code, 422)
        self.assertEqual(self.client.get("/triage/missing").status_code, 404)
