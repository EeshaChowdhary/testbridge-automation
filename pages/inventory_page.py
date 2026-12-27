
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def sort_by(self, value):
        dropdown = self.driver.find_element(
            By.CSS_SELECTOR, "[data-test='product-sort-container']"
        )
        Select(dropdown).select_by_value(value)

    def prices(self):
        items = self.driver.find_elements(
            By.CLASS_NAME, "inventory_item_price"
        )
        return [float(item.text.replace("$", "")) for item in items]

    def names(self):
        wait = WebDriverWait(
            self.driver,
            10,
            ignored_exceptions=(StaleElementReferenceException,)
        )

        return wait.until(
            lambda driver: [
                item.text
                for item in driver.find_elements(
                    By.CLASS_NAME, "inventory_item_name"
                )
            ] or False
        )

    def add_to_cart(self, product_id):
        self.driver.find_element(
            By.ID, f"add-to-cart-{product_id}"
        ).click()

    def remove_from_cart(self, product_id):
        self.driver.find_element(
            By.ID, f"remove-{product_id}"
        ).click()

    def cart_count(self):
        badges = self.driver.find_elements(
            By.CLASS_NAME, "shopping_cart_badge"
        )
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        WebDriverWait(self.driver, 10).until(
            EC.url_contains("cart.html")
        )
