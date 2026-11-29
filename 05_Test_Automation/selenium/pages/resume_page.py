"""
resume_page.py — Page Object for /resume (Resume Analyzer & Management).
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class ResumePage(BasePage):
    URL = f"{BASE_URL}/resume"

    HEADING = (By.XPATH, "//h1[contains(., 'Resume')] | //h2[contains(., 'Resume')]")
    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")
    UPLOAD_HINT = (By.XPATH, "//*[contains(text(), 'PDF only') or contains(text(), 'Upload New Resume PDF')]")
    ERROR_TOAST = (By.CSS_SELECTOR, "[role='status'], [role='alert'], [class*='toast']")
    EMPTY_OR_HISTORY = (By.XPATH, "//*[contains(text(), 'History') or contains(text(), 'No resumes') or contains(text(), 'ATS Score')]")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_url_contains("/resume")
        return self

    def upload_file(self, abs_file_path: str):
        file_input = self.wait_for_element(*self.FILE_INPUT)
        file_input.send_keys(abs_file_path)
        return self

    def is_upload_zone_visible(self) -> bool:
        return self.is_element_present(*self.UPLOAD_HINT, timeout=5)
