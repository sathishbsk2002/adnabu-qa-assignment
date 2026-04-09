from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    PASSWORD_INPUT = (By.NAME, "password")
    ENTER_BUTTON = (By.XPATH, "//button[@type='submit']")

    def login(self, password):
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.ENTER_BUTTON)