"""
config.py — Centralised configuration for Selenium tests.
All values loaded from .env.test; never hardcoded.
"""
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env.test"))

BASE_URL = os.getenv("TEST_FRONTEND_URL", "http://localhost:5173")
API_URL = os.getenv("TEST_BASE_URL", "http://localhost:8000")
TEST_EMAIL = os.getenv("TEST_EMAIL", "testuser1@example.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "TestPass123!")
TIMEOUT = int(os.getenv("SELENIUM_TIMEOUT", "15"))

