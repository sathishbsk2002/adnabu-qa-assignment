from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchResultsPage(BasePage):
    PRODUCT = (By.XPATH, "//a[contains(text(),'Selling Plans Ski Wax') and @id='CardLink--7801364283482']")

    def select_product(self):
        self.click(self.PRODUCT)