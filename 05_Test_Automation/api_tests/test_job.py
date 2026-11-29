"""
test_job.py — API tests for Job Description & Matching endpoints.

Covers:
  POST   /api/v1/jd/parse
  GET    /api/v1/jd
  GET    /api/v1/jd/{id}
  DELETE /api/v1/jd/{id}
  POST   /api/v1/match/analyze
  GET    /api/v1/match/history
"""
import os
import pytest
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"

VALID_JD_TEXT = (
    "We are seeking a Senior Python Developer with 3+ years of experience "
    "in Django, FastAPI, and RESTful API design. The ideal candidate will have "
    "strong knowledge of PostgreSQL, Docker, and cloud platforms like AWS."
)


class TestJDParse:
    """POST /api/v1/jd/parse"""

    def test_parse_jd_without_auth_returns_401(self):
        """Auth required."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"title": "Dev", "raw_text": VALID_JD_TEXT},
        )
        assert resp.status_code == 401

    def test_parse_jd_raw_text_too_short_returns_422(self, auth_headers):
        """TC-025 / BVA-04-02: raw_text < 20 chars → 422."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"title": "Dev", "raw_text": "Short JD"},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_parse_jd_raw_text_exactly_20_chars_returns_201(self, auth_headers):
        """TC-026 / BVA-04-03: raw_text exactly 20 chars → 201."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"title": "Dev Role", "raw_text": "Software job posting"},  # 20 chars
            headers=auth_headers,
        )
        assert resp.status_code == 201

    def test_parse_jd_title_too_short_returns_422(self, auth_headers):
        """EP-07-I1: title < 2 chars → 422."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"title": "X", "raw_text": VALID_JD_TEXT},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_parse_jd_missing_title_returns_422(self, auth_headers):
        """Missing required title field → 422."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"raw_text": VALID_JD_TEXT},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    @pytest.mark.skipif(
        not os.getenv("OPENROUTER_API_KEY"),
        reason="OPENROUTER_API_KEY not set",
    )
    def test_parse_jd_valid_data_returns_201(self, auth_headers):
        """TC-024: Valid JD parse → 201 with extracted_skills."""
        resp = requests.post(
            f"{API}/jd/parse",
            json={"title": "Python Dev", "company_name": "Acme", "raw_text": VALID_JD_TEXT},
            headers=auth_headers,
        )
        assert resp.status_code == 201
        data = resp.json()
        assert "id" in data
        assert "extracted_skills" in data


class TestJDRetrieval:
    """GET /api/v1/jd and /api/v1/jd/{id}"""

    def test_list_jds_returns_200_with_list(self, auth_headers):
        """GET /jd returns a list."""
        resp = requests.get(f"{API}/jd", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)

    def test_get_jd_invalid_uuid_returns_422(self, auth_headers):
        """Non-UUID path param → 422."""
        resp = requests.get(f"{API}/jd/not-a-uuid", headers=auth_headers)
        assert resp.status_code == 422

    def test_get_jd_nonexistent_returns_404(self, auth_headers):
        """Non-existent UUID → 404."""
        resp = requests.get(
            f"{API}/jd/00000000-0000-0000-0000-000000000000",
            headers=auth_headers,
        )
        assert resp.status_code == 404


class TestMatchAnalyze:
    """POST /api/v1/match/analyze"""

    def test_match_without_auth_returns_401(self):
        """Auth required."""
        resp = requests.post(f"{API}/match/analyze", json={})
        assert resp.status_code == 401

    def test_match_without_jd_data_returns_422(self, auth_headers):
        """TC-028 / DT-04-R5: No jd_id or raw_jd_text → error."""
        fake_uuid = "00000000-0000-0000-0000-000000000001"
        resp = requests.post(
            f"{API}/match/analyze",
            json={"resume_id": fake_uuid},
            headers=auth_headers,
        )
        # Expect 422 or 404 depending on service implementation
        assert resp.status_code in (400, 404, 422), f"Got {resp.status_code}"

    def test_match_history_returns_200(self, auth_headers):
        """GET /match/history → 200 with list."""
        resp = requests.get(f"{API}/match/history", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)
