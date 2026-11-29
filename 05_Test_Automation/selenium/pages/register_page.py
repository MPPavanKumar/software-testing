"""
register_page.py — Page Object for /register page.
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class RegisterPage(BasePage):
    URL = f"{BASE_URL}/register"

    FULL_NAME_INPUT = (By.CSS_SELECTOR, "input[name='full_name'], input[placeholder*='name' i], input[id*='name' i]")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_TOAST = (By.CSS_SELECTOR, "[class*='toast'], [role='alert']")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_visible(*self.EMAIL_INPUT)
        return self

    def register(self, full_name: str, email: str, password: str):
        name_field = self.wait_for_clickable(*self.FULL_NAME_INPUT)
        name_field.clear()
        name_field.send_keys(full_name)

        email_field = self.wait_for_clickable(*self.EMAIL_INPUT)
        email_field.clear()
        email_field.send_keys(email)

        pw_field = self.wait_for_clickable(*self.PASSWORD_INPUT)
        pw_field.clear()
        pw_field.send_keys(password)

        self.wait_for_clickable(*self.SUBMIT_BUTTON).click()
        return self

    def wait_for_redirect_to_dashboard(self):
        self.wait_for_url_contains("/dashboard")
