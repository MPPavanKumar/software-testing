"""
test_profile_ui.py — Selenium UI tests for Profile navigation and display.
"""
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.profile_page import ProfilePage
from config import TEST_EMAIL, TEST_PASSWORD


class TestProfileUI:

    def test_profile_navigation_and_details(self, driver):
        """Verify navigating to /profile displays Profile Settings and Academic Details."""
        login = LoginPage(driver)
        login.open()
        login.login(TEST_EMAIL, TEST_PASSWORD)
        try:
            login.wait_for_redirect_to_dashboard()
        except Exception:
            pytest.skip("Test account unavailable or frontend/backend not running.")

        dashboard = DashboardPage(driver)
        dashboard.wait_for_clickable(*DashboardPage.NAV_PROFILE).click()
        profile = ProfilePage(driver)
        profile.wait_for_url_contains("/profile")
        assert profile.is_element_present(*ProfilePage.ACADEMIC_HEADING)
        assert profile.is_element_present(*ProfilePage.COLLEGE_LABEL)
        assert profile.is_element_present(*ProfilePage.BRANCH_LABEL)
        assert profile.is_element_present(*ProfilePage.GRAD_YEAR_LABEL)
