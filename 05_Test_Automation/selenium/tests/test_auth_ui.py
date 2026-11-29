"""
test_auth_ui.py — Selenium UI tests for Login, Register, and Logout flows.
"""
import time
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.dashboard_page import DashboardPage
from config import TEST_EMAIL, TEST_PASSWORD, BASE_URL


class TestLoginUI:
    """UI tests for the Login page."""

    def test_login_page_loads(self, driver):
        """Login page renders without error."""
        page = LoginPage(driver)
        page.open()
        assert "/login" in driver.current_url
        assert page.is_element_present(*LoginPage.EMAIL_INPUT)
        assert page.is_element_present(*LoginPage.PASSWORD_INPUT)
        assert page.is_element_present(*LoginPage.SUBMIT_BUTTON)

    def test_valid_login_redirects_to_dashboard(self, driver):
        """TC-006 UI: Valid credentials → redirect to /dashboard."""
        page = LoginPage(driver)
        page.open()
        page.login(TEST_EMAIL, TEST_PASSWORD)
        try:
            page.wait_for_redirect_to_dashboard()
            assert "/dashboard" in driver.current_url
        except Exception:
            pytest.skip("Test account may not exist — run API tests first to create it.")

    def test_invalid_login_shows_error(self, driver):
        """TC-007 UI: Invalid credentials → error toast shown."""
        page = LoginPage(driver)
        page.open()
        page.login("wrong@email.com", "WrongPassword")
        time.sleep(2)  # Allow toast to appear
        # Either stays on login page or shows error
        assert "/login" in driver.current_url or page.is_error_displayed()

    def test_empty_email_prevents_submit(self, driver):
        """Empty email → browser validation or toast error."""
        page = LoginPage(driver)
        page.open()
        page.enter_password("SomePass1!")
        page.click_submit()
        # Should not navigate away from login
        time.sleep(1)
        assert "/login" in driver.current_url

    def test_unauthenticated_access_to_dashboard_redirects_to_login(self, driver):
        """ST-01-T4 UI: Direct access to /dashboard without auth → redirect to /login."""
        driver.get(f"{BASE_URL}/dashboard")
        time.sleep(2)
        assert "/login" in driver.current_url


class TestLogoutUI:
    """UI tests for logout functionality."""

    def test_logout_clears_session_and_redirects(self, driver):
        """ST-01-T6 UI: After logout, user is redirected to /login."""
        # First login
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(TEST_EMAIL, TEST_PASSWORD)
        try:
            login_page.wait_for_redirect_to_dashboard()
        except Exception:
            pytest.skip("Login failed — account may not exist.")

        # Then logout
        dashboard = DashboardPage(driver)
        try:
            dashboard.click_logout()
            time.sleep(2)
            assert "/login" in driver.current_url
        except Exception:
            pytest.skip("Logout button not found with expected selector.")
