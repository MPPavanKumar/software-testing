"""
test_job_match_ui.py — Selenium UI tests for Company Match form validation.
"""
import time
import pytest
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.job_match_page import JobMatchPage
from config import TEST_EMAIL, TEST_PASSWORD


@pytest.fixture
def job_match_page(driver):
    login = LoginPage(driver)
    login.open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    try:
        login.wait_for_redirect_to_dashboard()
    except Exception:
        pytest.skip("Test account unavailable or frontend/backend not running.")
    page = JobMatchPage(driver)
    page.open()
    return page


class TestJobMatchUI:

    def test_company_match_page_loads(self, job_match_page):
        """Verify Company Match page renders form inputs and Saved JDs section."""
        assert "/company-match" in job_match_page.get_current_url()
        assert job_match_page.is_element_present(*JobMatchPage.TITLE_INPUT)
        assert job_match_page.is_element_present(*JobMatchPage.COMPANY_INPUT)
        assert job_match_page.is_element_present(*JobMatchPage.JD_TEXTAREA)
        assert job_match_page.is_element_present(*JobMatchPage.SAVED_JDS_HEADING)

    def test_company_match_empty_jd_prevents_submission(self, job_match_page):
        """Submitting with empty JD textarea does not trigger analysis or navigation."""
        job_match_page.fill_form("QA Engineer", "TestCorp", "")
        job_match_page.click_analyze()
        time.sleep(1)
        assert "/company-match" in job_match_page.get_current_url()
