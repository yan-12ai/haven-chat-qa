"""Shared pytest setup: one fresh Chrome browser per test, and a screenshot when a test fails."""
import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.chat_page import ChatPage

# The live demo is the default. Point BASE_URL at a local build to test that instead:
#   BASE_URL=http://localhost:4173/ pytest
BASE_URL = os.getenv("BASE_URL", "https://yan-12ai.github.io/haven-chat/")
SCREENSHOT_DIR = Path(__file__).parent / "reports" / "screenshots"

DESKTOP_SIZE = (1280, 800)
MOBILE_SIZE = (390, 844)  # iPhone 12/13/14 size


def make_driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADED") != "1":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Optional overrides for machines where Chrome/ChromeDriver are not in the usual place.
    if os.getenv("CHROME_BINARY"):
        options.binary_location = os.environ["CHROME_BINARY"]
    service = Service(os.environ["CHROMEDRIVER"]) if os.getenv("CHROMEDRIVER") else Service()
    driver = webdriver.Chrome(options=options, service=service)
    driver.set_window_size(*DESKTOP_SIZE)
    return driver


@pytest.fixture
def driver():
    # A new browser per test means localStorage starts empty, so tests don't affect each other.
    driver = make_driver()
    yield driver
    driver.quit()


@pytest.fixture
def chat(driver):
    return ChatPage(driver, BASE_URL).open()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot as evidence whenever a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.fixturenames:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        item.funcargs["driver"].save_screenshot(str(SCREENSHOT_DIR / f"{item.name}.png"))
