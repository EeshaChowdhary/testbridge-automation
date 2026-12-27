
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

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    browser.quit()
