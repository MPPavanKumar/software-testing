"""
test_auth.py — API tests for Authentication endpoints.

Covers:
  POST /api/v1/auth/register
  POST /api/v1/auth/login
  GET  /api/v1/auth/me
  PUT  /api/v1/auth/profile

Techniques: EP, BVA, Decision Table, State Transition
"""
import time
import pytest
import requests

_TS = int(time.time())


class TestUserRegistration:
    """POST /api/v1/auth/register"""

    def test_register_valid_user_returns_201(self, base_url):
        """TC-001: Valid registration returns 201 + token."""
        payload = {
            "email": f"valid_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "Valid User",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 201
        data = resp.json()
        assert "access_token" in data
        assert "user" in data
        assert data["user"]["email"] == payload["email"]

    def test_register_duplicate_email_returns_409(self, base_url, registered_user):
        """TC-002: Duplicate email returns 409 Conflict."""
        from conftest import TEST_EMAIL, TEST_PASSWORD, TEST_FULL_NAME
        payload = {
            "email": TEST_EMAIL,
            "password": TEST_PASSWORD,
            "full_name": TEST_FULL_NAME,
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 409
        assert "already exists" in resp.json()["detail"].lower()

    def test_register_invalid_email_format_returns_422(self, base_url):
        """TC-005 / EP-01-I1: Invalid email format."""
        payload = {
            "email": "notanemail",
            "password": "TestPass1!",
            "full_name": "Test User",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422

    def test_register_password_exactly_8_chars_returns_201(self, base_url):
        """TC-003 / BVA-01-03: Password of exactly 8 chars is valid."""
        payload = {
            "email": f"bva8_{_TS}@test.com",
            "password": "Passw0rd",  # exactly 8 chars
            "full_name": "BVA User",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 201

    def test_register_password_7_chars_returns_422(self, base_url):
        """TC-004 / BVA-01-02: Password of 7 chars is invalid."""
        payload = {
            "email": f"bva7_{_TS}@test.com",
            "password": "Pass123",  # 7 chars
            "full_name": "BVA User",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422

    def test_register_fullname_2_chars_returns_201(self, base_url):
        """BVA-02-03: Full name of 2 chars is valid minimum."""
        payload = {
            "email": f"fn2_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "Jo",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 201

    def test_register_fullname_1_char_returns_422(self, base_url):
        """BVA-02-02: Full name of 1 char is invalid."""
        payload = {
            "email": f"fn1_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "J",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422

    def test_register_graduation_year_2020_valid(self, base_url):
        """TC-012 / BVA-03-02: Graduation year 2020 is minimum valid."""
        payload = {
            "email": f"yr2020_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "Year User",
            "graduation_year": 2020,
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 201

    def test_register_graduation_year_2019_invalid(self, base_url):
        """TC-013 / BVA-03-01: Graduation year 2019 is below minimum."""
        payload = {
            "email": f"yr2019_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "Year User",
            "graduation_year": 2019,
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422

    def test_register_graduation_year_2036_invalid(self, base_url):
        """BVA-03-07: Graduation year 2036 is above maximum."""
        payload = {
            "email": f"yr2036_{_TS}@test.com",
            "password": "TestPass1!",
            "full_name": "Year User",
            "graduation_year": 2036,
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422

    def test_register_missing_required_field_returns_422(self, base_url):
        """Missing full_name returns 422."""
        payload = {
            "email": f"nofn_{_TS}@test.com",
            "password": "TestPass1!",
        }
        resp = requests.post(f"{base_url}/auth/register", json=payload)
        assert resp.status_code == 422


class TestUserLogin:
    """POST /api/v1/auth/login"""

    def test_login_valid_credentials_returns_200(self, base_url, registered_user):
        """TC-006 / DT-01-R1: Valid credentials return 200 + token."""
        from conftest import TEST_EMAIL, TEST_PASSWORD
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": TEST_EMAIL, "password": TEST_PASSWORD},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    def test_login_wrong_password_returns_401(self, base_url, registered_user):
        """TC-007 / DT-01-R4: Wrong password returns 401."""
        from conftest import TEST_EMAIL
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": TEST_EMAIL, "password": "WrongPassword999"},
        )
        assert resp.status_code == 401
        assert "invalid" in resp.json()["detail"].lower()

    def test_login_nonexistent_email_returns_401(self, base_url):
        """DT-01-R3: Non-existent email returns 401."""
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": "nobody@nowhere.com", "password": "TestPass1!"},
        )
        assert resp.status_code == 401

    def test_login_invalid_email_format_returns_422(self, base_url):
        """DT-01-R2: Invalid email format returns 422."""
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": "notanemail", "password": "TestPass1!"},
        )
        assert resp.status_code == 422


class TestGetCurrentUser:
    """GET /api/v1/auth/me"""

    def test_get_me_with_valid_token_returns_200(self, base_url, auth_headers, user_data):
        """TC-010 / ST-01-T5: Valid token returns user profile."""
        resp = requests.get(f"{base_url}/auth/me", headers=auth_headers)
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == user_data["id"]
        assert data["email"] == user_data["email"]
        assert "hashed_password" not in data

    def test_get_me_without_token_returns_401(self, base_url):
        """TC-008 / EP-11-I1: No token returns 401."""
        resp = requests.get(f"{base_url}/auth/me")
        assert resp.status_code == 401

    def test_get_me_with_malformed_token_returns_401(self, base_url):
        """TC-009 / EP-11-I2: Malformed token returns 401."""
        headers = {"Authorization": "Bearer this.is.not.valid"}
        resp = requests.get(f"{base_url}/auth/me", headers=headers)
        assert resp.status_code == 401

    def test_get_me_with_wrong_scheme_returns_401(self, base_url):
        """EP-11-I4: Basic auth scheme instead of Bearer returns 401."""
        headers = {"Authorization": "Basic dXNlcjpwYXNz"}
        resp = requests.get(f"{base_url}/auth/me", headers=headers)
        assert resp.status_code == 401


class TestUpdateProfile:
    """PUT /api/v1/auth/profile"""

    def test_update_profile_valid_data(self, base_url, auth_headers):
        """TC-011: Update profile with valid data."""
        payload = {
            "full_name": "Updated Full Name",
            "college": "Test University",
            "branch": "Information Technology",
            "graduation_year": 2025,
        }
        resp = requests.put(f"{base_url}/auth/profile", json=payload, headers=auth_headers)
        assert resp.status_code == 200
        data = resp.json()
        assert data["full_name"] == "Updated Full Name"
        assert data["college"] == "Test University"

    def test_update_profile_without_token_returns_401(self, base_url):
        """Profile update requires auth."""
        resp = requests.put(
            f"{base_url}/auth/profile",
            json={"full_name": "Hacker"},
        )
        assert resp.status_code == 401

    def test_update_profile_graduation_year_boundary_max(self, base_url, auth_headers):
        """BVA-03-06: graduation_year=2035 is valid maximum."""
        resp = requests.put(
            f"{base_url}/auth/profile",
            json={"graduation_year": 2035},
            headers=auth_headers,
        )
        assert resp.status_code == 200

    def test_update_profile_graduation_year_above_max(self, base_url, auth_headers):
        """BVA-03-07: graduation_year=2036 is invalid."""
        resp = requests.put(
            f"{base_url}/auth/profile",
            json={"graduation_year": 2036},
            headers=auth_headers,
        )
        assert resp.status_code == 422
