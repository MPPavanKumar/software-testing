"""
interview_page.py — Page Object for /interview (AI Mock Interview).
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class InterviewPage(BasePage):
    URL = f"{BASE_URL}/interview"

    HEADING = (By.XPATH, "//h1[contains(., 'Mock Interview')]")
    ROLE_SELECT = (By.XPATH, "//label[contains(., 'Target Role')]/following-sibling::select")
    COMPANY_SELECT = (By.XPATH, "//label[contains(., 'Target Company')]/following-sibling::select")
    CUSTOM_ROLE_INPUT = (By.CSS_SELECTOR, "input[placeholder*='Lead iOS Developer']")
    CUSTOM_COMPANY_INPUT = (By.CSS_SELECTOR, "input[placeholder*='OpenAI, Stripe']")
    QUICK_COMPANY_AMAZON = (By.XPATH, "//button[normalize-space()='Amazon']")
    START_BUTTON = (By.CSS_SELECTOR, "form button[type='submit']")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_visible(*self.HEADING)
        return self

    def select_role(self, role_name: str):
        select_el = self.wait_for_visible(*self.ROLE_SELECT)
        Select(select_el).select_by_visible_text(role_name)
        return self

    def select_company(self, company_name: str):
        select_el = self.wait_for_visible(*self.COMPANY_SELECT)
        Select(select_el).select_by_visible_text(company_name)
        return self

    def click_quick_company(self, company_name: str):
        locator = (By.XPATH, f"//button[normalize-space()='{company_name}']")
        self.wait_for_clickable(*locator).click()
        return self
