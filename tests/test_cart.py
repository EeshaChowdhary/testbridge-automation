
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


@pytest.fixture
def inventory(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    return InventoryPage(driver)


def test_add_two_products(inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)

    assert inventory.cart_count() == 2


def test_remove_product(inventory):
    inventory.add_to_cart(BACKPACK)

    assert inventory.cart_count() == 1

    inventory.remove_from_cart(BACKPACK)

    assert inventory.cart_count() == 0


def test_cart_shows_added_product(inventory):
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()

    assert inventory.names() == ["Sauce Labs Backpack"]
