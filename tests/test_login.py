
from pages.login_page import LoginPage


def test_valid_login(driver):
    page = LoginPage(driver)
    page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url


def test_locked_out_user(driver):
    page = LoginPage(driver)
    page.login("locked_out_user", "secret_sauce")

    assert "locked out" in page.error_message().lower()
