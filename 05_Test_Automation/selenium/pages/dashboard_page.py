"""
dashboard_page.py — Page Object for /dashboard page.
"""
from selenium.webdriver.common.by import By
from .base_page import BasePage


class DashboardPage(BasePage):
    # Navigation links in AppLayout sidebar
    NAV_RESUME = (By.XPATH, "//a[contains(@href, '/resume')]")
    NAV_COMPANY_MATCH = (By.XPATH, "//a[contains(@href, '/company-match')]")
    NAV_INTERVIEW = (By.XPATH, "//a[contains(@href, '/interview')]")
    NAV_ROADMAP = (By.XPATH, "//a[contains(@href, '/roadmap')]")
    NAV_CHAT = (By.XPATH, "//a[contains(@href, '/chat')]")
    NAV_ANALYTICS = (By.XPATH, "//a[contains(@href, '/analytics')]")
    NAV_PROFILE = (By.XPATH, "//a[contains(@href, '/profile')]")

    # Logout button
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Logout') or contains(text(), 'Sign out') or contains(text(), 'Log out')]")

    def wait_for_load(self):
        self.wait_for_url_contains("/dashboard")
        return self

    def is_dashboard_loaded(self) -> bool:
        return "/dashboard" in self.get_current_url()

    def click_logout(self):
        btn = self.wait_for_clickable(*self.LOGOUT_BUTTON)
        btn.click()
        return self

    def navigate_to_resume(self):
        self.wait_for_clickable(*self.NAV_RESUME).click()
        self.wait_for_url_contains("/resume")

    def navigate_to_company_match(self):
        self.wait_for_clickable(*self.NAV_COMPANY_MATCH).click()
        self.wait_for_url_contains("/company-match")

    def navigate_to_interview(self):
        self.wait_for_clickable(*self.NAV_INTERVIEW).click()
        self.wait_for_url_contains("/interview")

    def navigate_to_analytics(self):
        self.wait_for_clickable(*self.NAV_ANALYTICS).click()
        self.wait_for_url_contains("/analytics")
