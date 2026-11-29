"""
profile_page.py — Page Object for /profile (Profile Settings).
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import BASE_URL


class ProfilePage(BasePage):
    URL = f"{BASE_URL}/profile"

    HEADING = (By.XPATH, "//h1[contains(., 'Profile Settings')]")
    ACADEMIC_HEADING = (By.XPATH, "//h3[contains(., 'Academic Details')]")
    COLLEGE_LABEL = (By.XPATH, "//p[contains(., 'College / University')]")
    BRANCH_LABEL = (By.XPATH, "//p[contains(., 'Branch')]")
    GRAD_YEAR_LABEL = (By.XPATH, "//p[contains(., 'Graduation Year')]")

    def open(self):
        self.navigate_to(self.URL)
        self.wait_for_visible(*self.HEADING)
        return self
