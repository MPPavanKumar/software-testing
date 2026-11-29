"""
test_roadmap.py — API tests for Learning Roadmap endpoints.
"""
import os
import pytest
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


class TestRoadmapGenerate:

    def test_generate_without_auth_returns_401(self):
        resp = requests.post(f"{API}/roadmap/generate", json={"target_role": "Dev"})
        assert resp.status_code == 401

    def test_generate_target_role_too_short_returns_422(self, auth_headers):
        """BVA-09-01: target_role 1 char → 422."""
        resp = requests.post(
            f"{API}/roadmap/generate",
            json={"target_role": "A"},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_generate_missing_target_role_returns_422(self, auth_headers):
        resp = requests.post(f"{API}/roadmap/generate", json={}, headers=auth_headers)
        assert resp.status_code == 422

    @pytest.mark.skipif(not os.getenv("OPENROUTER_API_KEY"), reason="AI key not set")
    def test_generate_valid_roadmap_returns_201(self, auth_headers):
        resp = requests.post(
            f"{API}/roadmap/generate",
            json={"target_role": "Full Stack Developer"},
            headers=auth_headers,
        )
        assert resp.status_code == 201
        data = resp.json()
        assert "weekly_plan" in data
        assert len(data["weekly_plan"]) > 0
        assert data["progress_percentage"] == 0


class TestRoadmapProgress:

    def test_update_progress_valid_min_returns_200(self, auth_headers):
        """BVA-06-02: progress=0 is valid minimum."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/roadmap/{fake_id}/progress",
            json={"progress_percentage": 0},
            headers=auth_headers,
        )
        # 404 is fine — means validation passed, roadmap just not found
        assert resp.status_code in (200, 404)

    def test_update_progress_above_max_returns_422(self, auth_headers):
        """TC-034 / BVA-06-07: progress=101 → 422."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/roadmap/{fake_id}/progress",
            json={"progress_percentage": 101},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_update_progress_below_min_returns_422(self, auth_headers):
        """TC-034 / BVA-06-01: progress=-1 → 422."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/roadmap/{fake_id}/progress",
            json={"progress_percentage": -1},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_update_progress_at_max_valid(self, auth_headers):
        """TC-033 / BVA-06-06: progress=100 is valid maximum."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        resp = requests.patch(
            f"{API}/roadmap/{fake_id}/progress",
            json={"progress_percentage": 100},
            headers=auth_headers,
        )
        assert resp.status_code in (200, 404)

    def test_list_roadmaps_returns_200(self, auth_headers):
        resp = requests.get(f"{API}/roadmap", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)
