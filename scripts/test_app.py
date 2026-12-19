#!/usr/bin/env python3
"""
test_app.py
Automated integration tests for the Flask application routes and API endpoints.
"""

import sys
from pathlib import Path
import unittest

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from app import app

class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_homepage(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Sentiment Sentinel', response.data)
        self.assertIn(b'Standard Bank', response.data)
        self.assertIn(b'Capitec Bank', response.data)

    def test_bank_profile_routes(self):
        for bank_id in ["standard_bank", "firstrand_fnb", "nedbank", "absa", "capitec"]:
            response = self.app.get(f'/bank/{bank_id}')
            self.assertEqual(response.status_code, 200, f"Failed for {bank_id}")
            self.assertIn(b'10-Year', response.data)

    def test_compare_route(self):
        response = self.app.get('/compare?metric=net_sentiment_pct')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Multi-Bank', response.data)

        # Test another metric
        response = self.app.get('/compare?metric=digital_active_users_m&banks=standard_bank&banks=capitec')
        self.assertEqual(response.status_code, 200)

    def test_extracts_guide(self):
        response = self.app.get('/extracts-guide')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'What Extracts are Important', response.data)

    def test_sandbox_route(self):
        response = self.app.get('/sandbox')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Interactive Grievance', response.data)

    def test_reports_route(self):
        response = self.app.get('/reports')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Reports Library', response.data)

    def test_api_analyze(self):
        payload = {"text": "Capitec app crashed during load shedding in Sandton! Absolutely useless service!"}
        response = self.app.post('/api/analyze', json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("anger_index", data)
        self.assertIn("vader_compound", data)
        self.assertIn("severity", data)
        self.assertGreater(data["anger_index"], 40.0)

    def test_download_datasets(self):
        for fmt in ["csv", "json", "sqlite"]:
            response = self.app.get(f'/download/dataset/{fmt}')
            self.assertEqual(response.status_code, 200, f"Failed for format {fmt}")

    def test_download_notebook(self):
        for nb in [
            "01_standard_bank_extract.ipynb",
            "02_firstrand_fnb_extract.ipynb",
            "03_nedbank_extract.ipynb",
            "04_absa_extract.ipynb",
            "05_capitec_extract.ipynb",
            "06_master_consolidation_and_analytics.ipynb"
        ]:
            response = self.app.get(f'/download/notebook/{nb}')
            self.assertEqual(response.status_code, 200, f"Notebook download failed for {nb}")

    def test_index_page_notebook_links_valid(self):
        """Verify all notebook links on the homepage return HTTP 200."""
        import re
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        links = re.findall(r'href="(/download/notebook/[^"]+)"', response.data.decode('utf-8'))
        self.assertEqual(len(links), 5, "Expected 5 notebook download links on homepage")
        for link in links:
            nb_resp = self.app.get(link)
            self.assertEqual(nb_resp.status_code, 200, f"Link on index page returned error: {link}")

    def test_bank_profile_notebook_links_valid(self):
        """Verify notebook links on individual bank profile pages return HTTP 200."""
        import re
        for bank_id in ["standard_bank", "firstrand_fnb", "nedbank", "absa", "capitec"]:
            response = self.app.get(f'/bank/{bank_id}')
            self.assertEqual(response.status_code, 200)
            links = re.findall(r'href="(/download/notebook/[^"]+)"', response.data.decode('utf-8'))
            self.assertTrue(len(links) >= 1, f"No notebook download link on /bank/{bank_id}")
            for link in links:
                nb_resp = self.app.get(link)
                self.assertEqual(nb_resp.status_code, 200, f"Link on /bank/{bank_id} returned error: {link}")

if __name__ == '__main__':
    unittest.main()
