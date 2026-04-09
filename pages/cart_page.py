from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    CART_TITLE = (By.XPATH, "//h2[contains(text(),'Your cart')]")
    PRODUCT_NAME = (By.XPATH, "//a[contains(text(),'Selling Plans Ski Wax')]")
    CHECKOUT_BTN = (By.XPATH, "//button[contains(text(),'Check out')]")

    def is_cart_displayed(self):
        return self.wait_for_element(self.CART_TITLE).is_displayed()

    def is_product_displayed(self):
        return self.wait_for_element(self.PRODUCT_NAME).is_displayed()

    def is_checkout_visible(self):
        return self.wait_for_element(self.CHECKOUT_BTN).is_displayed()