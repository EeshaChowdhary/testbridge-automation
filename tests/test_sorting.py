
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.parametrize("option, field, reverse", [
    ("az", "names", False),
    ("za", "names", True),
    ("lohi", "prices", False),
    ("hilo", "prices", True),
])
def test_sorting(driver, option, field, reverse):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.sort_by(option)
    values = getattr(inventory, field)()

    assert values, "No products found"
    assert values == sorted(values, reverse=reverse)
