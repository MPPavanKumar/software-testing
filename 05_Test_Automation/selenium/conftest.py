"""
conftest.py — Selenium WebDriver setup/teardown with screenshot-on-failure.

Requirements:
    pip install selenium webdriver-manager pytest pytest-html python-dotenv
"""
import os
import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv

# Load test environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env.test"))

SCREENSHOTS_DIR = os.path.join(
    os.path.dirname(__file__), "..", "..", "07_Screenshots"
)
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


def _build_driver() -> webdriver.Chrome:
    """Create and return a Chrome WebDriver instance."""
    options = Options()
    if os.getenv("CHROME_HEADLESS", "true").lower() == "true":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1366,768")
    options.add_argument("--disable-gpu")
    options.add_argument("--log-level=3")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    try:
        driver = webdriver.Chrome(options=options)
    except Exception:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(0)  # Using explicit waits only
    return driver


@pytest.fixture(scope="function")
def driver(request):
    """
    Function-scoped WebDriver fixture.
    Captures a screenshot on test failure.
    """
    d = _build_driver()
    yield d

    # Screenshot on failure
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        name = request.node.name.replace("/", "_").replace(" ", "_")
        path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{name}_{ts}.png")
        d.save_screenshot(path)
        print(f"\n📸 Screenshot saved: {path}")

    d.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach test outcome to the request node for screenshot logic."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

