"""
test_interview.py — API tests for Mock Interview endpoints.

Covers:
  POST /api/v1/interview/generate
  POST /api/v1/interview/feedback
  POST /api/v1/interview/{id}/evaluate-question
  POST /api/v1/interview/{id}/complete
  GET  /api/v1/interview/sessions
  GET  /api/v1/interview/{id}
  DELETE /api/v1/interview/{id}
"""
import os
import pytest
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


class TestInterviewGenerate:
    """POST /api/v1/interview/generate"""

    def test_generate_without_auth_returns_401(self):
        resp = requests.post(f"{API}/interview/generate", json={"role": "Dev"})
        assert resp.status_code == 401

    def test_generate_role_too_short_returns_422(self, auth_headers):
        """TC-030 / BVA-08-02: role='A' (1 char) → 422."""
        resp = requests.post(
            f"{API}/interview/generate",
            json={"role": "A"},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_generate_missing_role_returns_422(self, auth_headers):
        """Missing required role field → 422."""
        resp = requests.post(
            f"{API}/interview/generate",
            json={"company_name": "Google"},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    @pytest.mark.skipif(
        not os.getenv("OPENROUTER_API_KEY"),
        reason="OPENROUTER_API_KEY not set",
    )
    def test_generate_valid_session_returns_201(self, auth_headers):
        """TC-029: Valid role → 201, session with 5 questions."""
        resp = requests.post(
            f"{API}/interview/generate",
            json={"role": "Software Engineer", "company_name": "Google"},
            headers=auth_headers,
        )
        assert resp.status_code == 201
        data = resp.json()
        assert len(data["questions"]) == 5
        assert "id" in data
        assert data["status"] in ("pending", "in_progress")


class TestInterviewSessions:
    """GET /api/v1/interview/sessions and /{id}"""

    def test_list_sessions_returns_200(self, auth_headers):
        resp = requests.get(f"{API}/interview/sessions", headers=auth_headers)
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)

    def test_get_session_invalid_uuid_returns_422(self, auth_headers):
        resp = requests.get(f"{API}/interview/not-a-uuid", headers=auth_headers)
        assert resp.status_code == 422

    def test_get_session_nonexistent_returns_404(self, auth_headers):
        resp = requests.get(
            f"{API}/interview/00000000-0000-0000-0000-000000000000",
            headers=auth_headers,
        )
        assert resp.status_code == 404

    def test_delete_nonexistent_session_returns_404(self, auth_headers):
        resp = requests.delete(
            f"{API}/interview/00000000-0000-0000-0000-000000000000",
            headers=auth_headers,
        )
        assert resp.status_code == 404


class TestInterviewFeedback:
    """POST /api/v1/interview/feedback"""

    def test_feedback_without_auth_returns_401(self):
        resp = requests.post(
            f"{API}/interview/feedback",
            json={"question": "What is Python?", "user_answer": "A language"},
        )
        assert resp.status_code == 401

    def test_feedback_missing_question_returns_422(self, auth_headers):
        resp = requests.post(
            f"{API}/interview/feedback",
            json={"user_answer": "Some answer"},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    @pytest.mark.skipif(
        not os.getenv("OPENROUTER_API_KEY"),
        reason="OPENROUTER_API_KEY not set",
    )
    def test_feedback_valid_request_returns_200(self, auth_headers):
        resp = requests.post(
            f"{API}/interview/feedback",
            json={
                "question": "What is a REST API?",
                "question_type": "technical",
                "user_answer": "REST API is an interface that uses HTTP methods.",
            },
            headers=auth_headers,
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "overall_score" in data
        assert 0 <= data["overall_score"] <= 100
