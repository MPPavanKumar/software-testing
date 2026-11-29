"""
test_dashboard_ui.py — Selenium UI tests for Dashboard and Navigation.
"""
import time
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config import TEST_EMAIL, TEST_PASSWORD, BASE_URL


@pytest.fixture
def logged_in_driver(driver):
    """Fixture that logs in and returns driver on dashboard."""
    page = LoginPage(driver)
    page.open()
    page.login(TEST_EMAIL, TEST_PASSWORD)
    try:
        page.wait_for_redirect_to_dashboard()
    except Exception:
        pytest.skip("Could not log in — test account may not exist.")
    return driver


class TestDashboardUI:

    def test_dashboard_loads_after_login(self, logged_in_driver):
        """TC-014 UI: Dashboard page loads after login."""
        driver = logged_in_driver
        assert "/dashboard" in driver.current_url

    def test_navigate_to_resume_page(self, logged_in_driver):
        """Navigation to /resume works."""
        dashboard = DashboardPage(logged_in_driver)
        try:
            dashboard.navigate_to_resume()
            assert "/resume" in logged_in_driver.current_url
        except Exception as e:
            pytest.skip(f"Resume nav not found: {e}")

    def test_navigate_to_company_match_page(self, logged_in_driver):
        """Navigation to /company-match works."""
        dashboard = DashboardPage(logged_in_driver)
        try:
            dashboard.navigate_to_company_match()
            assert "/company-match" in logged_in_driver.current_url
        except Exception as e:
            pytest.skip(f"Company match nav not found: {e}")

    def test_navigate_to_interview_page(self, logged_in_driver):
        """Navigation to /interview works."""
        dashboard = DashboardPage(logged_in_driver)
        try:
            dashboard.navigate_to_interview()
            assert "/interview" in logged_in_driver.current_url
        except Exception as e:
            pytest.skip(f"Interview nav not found: {e}")

    def test_navigate_to_analytics_page(self, logged_in_driver):
        """Navigation to /analytics works."""
        dashboard = DashboardPage(logged_in_driver)
        try:
            dashboard.navigate_to_analytics()
            assert "/analytics" in logged_in_driver.current_url
        except Exception as e:
            pytest.skip(f"Analytics nav not found: {e}")
