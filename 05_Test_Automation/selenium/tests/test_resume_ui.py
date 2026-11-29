"""
test_resume_ui.py — Selenium UI tests for Resume Analyzer & Management.
"""
import os
import time
import pytest
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from pages.login_page import LoginPage
from pages.resume_page import ResumePage
from config import TEST_EMAIL, TEST_PASSWORD

TEST_DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "test_data"))


@pytest.fixture
def resume_page(driver):
    login = LoginPage(driver)
    login.open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    try:
        login.wait_for_redirect_to_dashboard()
    except Exception:
        pytest.skip("Test account unavailable or frontend/backend not running.")
    page = ResumePage(driver)
    page.open()
    return page


class TestResumeUI:

    def test_resume_page_upload_zone_visible(self, resume_page):
        """Verify Resume Analyzer page loads and upload dropzone is visible."""
        assert "/resume" in resume_page.get_current_url()
        assert resume_page.is_upload_zone_visible()

    def test_resume_upload_rejects_non_pdf_file(self, resume_page):
        """TC-017 UI: Uploading a .txt file triggers client-side rejection toast."""
        txt_path = os.path.join(TEST_DATA_DIR, "test_resume.txt")
        if not os.path.exists(txt_path):
            pytest.skip("test_resume.txt not found")
        resume_page.upload_file(txt_path)
        time.sleep(1.5)
        assert resume_page.is_element_present(*ResumePage.ERROR_TOAST, timeout=5)
