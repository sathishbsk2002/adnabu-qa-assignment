from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    SEARCH_ICON = (By.XPATH, "//summary[contains(@class,'search')]")
    SEARCH_BOX = (By.NAME, "q")

    def search_product(self, product_name):
        self.click(self.SEARCH_ICON)
        self.send_keys(self.SEARCH_BOX, product_name)
        self.send_keys(self.SEARCH_BOX, "\n")  # press enter