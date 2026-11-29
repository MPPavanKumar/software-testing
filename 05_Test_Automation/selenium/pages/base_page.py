"""
base_page.py — BasePage class with common Selenium helper methods.
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def navigate_to(self, url: str):
        self.driver.get(url)

    def wait_for_url_contains(self, partial: str, timeout: int = None):
        t = timeout or TIMEOUT
        WebDriverWait(self.driver, t).until(EC.url_contains(partial))

    def wait_for_element(self, by: By, locator: str):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def wait_for_clickable(self, by: By, locator: str):
        return self.wait.until(EC.element_to_be_clickable((by, locator)))

    def wait_for_visible(self, by: By, locator: str):
        return self.wait.until(EC.visibility_of_element_located((by, locator)))

    def is_element_present(self, by: By, locator: str, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, locator))
            )
            return True
        except TimeoutException:
            return False

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_page_title(self) -> str:
        return self.driver.title
