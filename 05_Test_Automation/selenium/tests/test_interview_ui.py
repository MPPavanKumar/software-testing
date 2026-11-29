"""
test_interview_ui.py — Selenium UI tests for Mock Interview configuration.
"""
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.interview_page import InterviewPage
from config import TEST_EMAIL, TEST_PASSWORD


@pytest.fixture
def interview_page(driver):
    login = LoginPage(driver)
    login.open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    try:
        login.wait_for_redirect_to_dashboard()
    except Exception:
        pytest.skip("Test account unavailable or frontend/backend not running.")
    page = InterviewPage(driver)
    page.open()
    return page


class TestInterviewConfigUI:

    def test_interview_configuration_controls_render(self, interview_page):
        """Verify role dropdown, company dropdown, and start button render."""
        assert "/interview" in interview_page.get_current_url()
        assert interview_page.is_element_present(*InterviewPage.ROLE_SELECT)
        assert interview_page.is_element_present(*InterviewPage.COMPANY_SELECT)
        assert interview_page.is_element_present(*InterviewPage.START_BUTTON)

    def test_interview_custom_role_reveals_input(self, interview_page):
        """Selecting 'Custom Role' reveals custom role input field."""
        interview_page.select_role("Custom Role")
        assert interview_page.is_element_present(*InterviewPage.CUSTOM_ROLE_INPUT, timeout=5)

    def test_interview_custom_company_reveals_input(self, interview_page):
        """Selecting 'Custom Company' reveals custom company input field."""
        interview_page.select_company("Custom Company")
        assert interview_page.is_element_present(*InterviewPage.CUSTOM_COMPANY_INPUT, timeout=5)
