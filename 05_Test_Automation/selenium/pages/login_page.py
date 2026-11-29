"""
login_page.py — Page Object for /login page.
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class LoginPage(BasePage):
    URL = f"{BASE_URL}/login"

    # Locators — based on actual React form elements
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_TOAST = (By.CSS_SELECTOR, "[class*='toast'], [role='alert']")
    REGISTER_LINK = (By.XPATH, "//a[contains(@href, '/register') or contains(text(), 'Sign up') or contains(text(), 'Register')]")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_visible(*self.EMAIL_INPUT)
        return self

    def enter_email(self, email: str):
        field = self.wait_for_clickable(*self.EMAIL_INPUT)
        field.clear()
        field.send_keys(email)
        return self

    def enter_password(self, password: str):
        field = self.wait_for_clickable(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)
        return self

    def click_submit(self):
        self.wait_for_clickable(*self.SUBMIT_BUTTON).click()
        return self

    def login(self, email: str, password: str):
        """Full login flow."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()
        return self

    def is_error_displayed(self) -> bool:
        return self.is_element_present(*self.ERROR_TOAST, timeout=5)

    def wait_for_redirect_to_dashboard(self):
        self.wait_for_url_contains("/dashboard")
