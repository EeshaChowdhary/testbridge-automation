
import pytest

from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def checkout(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()

    page = CheckoutPage(driver)
    page.start()

    return page


def test_complete_order(checkout):
    checkout.enter_details("Test", "User", "500001")
    checkout.finish()

    assert checkout.confirmation() == "Thank you for your order!"


@pytest.mark.parametrize("first, last, postal_code, error", [
    ("", "User", "500001", "First Name is required"),
    ("Test", "", "500001", "Last Name is required"),
    ("Test", "User", "", "Postal Code is required"),
])
def test_missing_details(checkout, first, last, postal_code, error):
    checkout.enter_details(first, last, postal_code)

    assert error in checkout.error_message()
