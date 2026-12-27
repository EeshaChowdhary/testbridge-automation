
import os
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    # Prevent Chrome's password warning popup
    options.add_experimental_option(
        "prefs",
        {"profile.password_manager_leak_detection": False}
    )

    # Run Chrome in headless mode on GitHub Actions
    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    browser.quit()
