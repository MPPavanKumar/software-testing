"""
job_match_page.py — Page Object for /company-match (Job Description Matcher).
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class JobMatchPage(BasePage):
    URL = f"{BASE_URL}/company-match"

    HEADING = (By.XPATH, "//h1[contains(., 'Job Description Matcher')]")
    TITLE_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Full Stack Developer']")
    COMPANY_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Google, Microsoft']")
    JD_TEXTAREA = (By.CSS_SELECTOR, "textarea[placeholder*='Paste the full job description']")
    ANALYZE_BUTTON = (By.XPATH, "//button[contains(., 'Analyze Resume Match')]")
    SAVED_JDS_HEADING = (By.XPATH, "//h3[contains(., 'Saved Job Descriptions')]")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_visible(*self.HEADING)
        return self

    def fill_form(self, title: str, company: str, jd_text: str):
        if title:
            el = self.wait_for_clickable(*self.TITLE_INPUT)
            el.clear()
            el.send_keys(title)
        if company:
            el = self.wait_for_clickable(*self.COMPANY_INPUT)
            el.clear()
            el.send_keys(company)
        if jd_text:
            el = self.wait_for_clickable(*self.JD_TEXTAREA)
            el.clear()
            el.send_keys(jd_text)
        return self

    def click_analyze(self):
        self.wait_for_clickable(*self.ANALYZE_BUTTON).click()
        return self
