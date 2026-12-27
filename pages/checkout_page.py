
from selenium.webdriver.common.by import By


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    def start(self):
        self.driver.find_element(By.ID, "checkout").click()

    def enter_details(self, first, last, postal_code):
        self.driver.find_element(By.ID, "first-name").send_keys(first)
        self.driver.find_element(By.ID, "last-name").send_keys(last)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.driver.find_element(By.ID, "continue").click()

    def finish(self):
        self.driver.find_element(By.ID, "finish").click()

    def confirmation(self):
        return self.driver.find_element(
            By.CLASS_NAME, "complete-header"
        ).text

    def error_message(self):
        return self.driver.find_element(
            By.CSS_SELECTOR, "[data-test='error']"
        ).text
