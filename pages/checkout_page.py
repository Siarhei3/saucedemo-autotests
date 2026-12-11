from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Шаг 1: форма
    FIRST_NAME = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST_NAME = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL_CODE = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-test='continue']")
    # Шаг 2: Overview
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "[data-test='finish']")
    # Шаг 3: Complete
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def fill_info(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def continue_checkout(self):
        self.click(self.CONTINUE_BUTTON)

    def get_subtotal(self):
        return self.get_text(self.SUBTOTAL)

    def finish(self):
        self.click(self.FINISH_BUTTON)

    def get_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)