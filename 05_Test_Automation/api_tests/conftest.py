"""
conftest.py — Shared pytest fixtures for CareerPilot AI API tests.

Usage:
    cd 05_Test_Automation
    pytest api_tests/ -v --html=selenium/reports/api_report.html
"""
import time
import pytest
import requests
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env.test"))

BASE_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"

# ── Unique test user data (timestamp-based to avoid conflicts) ──────────────
_TS = int(time.time())
TEST_EMAIL = os.getenv("TEST_EMAIL", f"autotest_{_TS}@example.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "TestAutoPass1!")
TEST_FULL_NAME = "Automated Test User"


@pytest.fixture(scope="session")
def base_url():
    """Base API URL."""
    return API


@pytest.fixture(scope="session")
def registered_user(base_url):
    """
    Register a fresh test user for the session.
    Returns the registration response JSON.
    """
    payload = {
        "email": TEST_EMAIL,
        "password": TEST_PASSWORD,
        "full_name": TEST_FULL_NAME,
        "college": "Test Institute",
        "branch": "Computer Science",
        "graduation_year": 2025,
    }
    resp = requests.post(f"{base_url}/auth/register", json=payload)
    # If already registered from a previous partial run, login instead
    if resp.status_code == 409:
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": TEST_EMAIL, "password": TEST_PASSWORD},
        )
    assert resp.status_code in (200, 201), f"Setup failed: {resp.text}"
    return resp.json()


@pytest.fixture(scope="session")
def auth_token(registered_user):
    """JWT access token for the test user."""
    return registered_user["access_token"]


@pytest.fixture(scope="session")
def auth_headers(auth_token):
    """Authorization headers dict."""
    return {"Authorization": f"Bearer {auth_token}"}


@pytest.fixture(scope="session")
def user_data(registered_user):
    """User object from registration/login response."""
    return registered_user["user"]

