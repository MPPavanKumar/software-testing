"""
test_analytics.py — API tests for Analytics and Dashboard endpoints.
"""
import os
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


class TestDashboard:

    def test_dashboard_summary_with_valid_token(self, auth_headers):
        """TC-014: GET /dashboard/summary → 200."""
        resp = requests.get(f"{API}/dashboard/summary", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), dict)

    def test_dashboard_summary_without_auth_returns_401(self):
        """TC-015: No token → 401."""
        resp = requests.get(f"{API}/dashboard/summary")
        assert resp.status_code == 401


class TestAnalytics:

    def test_analytics_summary_with_valid_token(self, auth_headers):
        """TC-039: GET /analytics/summary → 200."""
        resp = requests.get(f"{API}/analytics/summary", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), dict)

    def test_analytics_summary_without_auth_returns_401(self):
        resp = requests.get(f"{API}/analytics/summary")
        assert resp.status_code == 401


class TestSecurityHeaders:

    def test_security_headers_present_on_response(self):
        """TC-040: Verify security headers on /health endpoint."""
        resp = requests.get(f"{os.getenv('TEST_BASE_URL', 'http://localhost:8000')}/health")
        assert resp.status_code == 200
        assert resp.headers.get("X-Frame-Options") == "DENY"
        assert resp.headers.get("X-Content-Type-Options") == "nosniff"
        assert "X-XSS-Protection" in resp.headers
        assert "Referrer-Policy" in resp.headers

    def test_health_endpoint_returns_healthy(self):
        resp = requests.get(f"{os.getenv('TEST_BASE_URL', 'http://localhost:8000')}/health")
        assert resp.status_code == 200
        assert resp.json()["status"] == "healthy"
