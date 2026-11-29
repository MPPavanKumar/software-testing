"""
test_chat.py — API tests for AI Career Copilot endpoints.
"""
import os
import pytest
import requests

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


class TestChatSend:

    def test_send_without_auth_returns_401(self):
        resp = requests.post(f"{API}/chat/send", json={"message": "Hello"})
        assert resp.status_code == 401

    def test_send_empty_message_returns_422(self, auth_headers):
        """TC-036 / EP-09-I1 / BVA-05-01: Empty message → 422."""
        resp = requests.post(
            f"{API}/chat/send",
            json={"message": ""},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_send_message_above_max_length_returns_422(self, auth_headers):
        """BVA-05-06: Message > 4000 chars → 422."""
        resp = requests.post(
            f"{API}/chat/send",
            json={"message": "A" * 4001},
            headers=auth_headers,
        )
        assert resp.status_code == 422

    def test_send_message_exactly_1_char_valid(self, auth_headers):
        """BVA-05-02: Message of 1 char is minimum valid."""
        # Only validation test — skip if no AI key
        if not os.getenv("OPENROUTER_API_KEY"):
            pytest.skip("OPENROUTER_API_KEY not set")
        resp = requests.post(
            f"{API}/chat/send",
            json={"message": "?"},
            headers=auth_headers,
        )
        assert resp.status_code == 201

    @pytest.mark.skipif(not os.getenv("OPENROUTER_API_KEY"), reason="AI key not set")
    def test_send_valid_message_returns_201(self, auth_headers):
        """TC-035: Valid message → 201 with AI response."""
        resp = requests.post(
            f"{API}/chat/send",
            json={"message": "How do I prepare for a Python interview?"},
            headers=auth_headers,
        )
        assert resp.status_code == 201
        data = resp.json()
        assert "message" in data
        assert data["sender"] == "assistant"


class TestChatHistory:

    def test_get_history_returns_200(self, auth_headers):
        resp = requests.get(f"{API}/chat/history", headers=auth_headers)
        assert resp.status_code == 200
        data = resp.json()
        assert "messages" in data
        assert "total_count" in data

    def test_get_history_without_auth_returns_401(self):
        resp = requests.get(f"{API}/chat/history")
        assert resp.status_code == 401

    def test_clear_history_returns_200(self, auth_headers):
        resp = requests.delete(f"{API}/chat/history", headers=auth_headers)
        assert resp.status_code == 200
        assert "message" in resp.json()

    def test_get_context_returns_200(self, auth_headers):
        resp = requests.get(f"{API}/chat/context", headers=auth_headers)
        assert resp.status_code == 200
        data = resp.json()
        assert "interviews_completed" in data
        assert "roadmap_progress" in data
