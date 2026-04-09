from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_add_ski_wax_to_cart():
    driver = get_driver()
    driver.get("https://adnabu-store-assignment1.myshopify.com/password")

    login = LoginPage(driver)
    home = HomePage(driver)
    search = SearchResultsPage(driver)
    product = ProductPage(driver)
    cart = CartPage(driver)

    login.login("adnabuQA")

    home.search_product("ski wax")

    search.select_product()

    product.add_to_cart()

    assert cart.is_cart_displayed()
    assert cart.is_product_displayed()
    assert cart.is_checkout_visible()

    driver.quit()