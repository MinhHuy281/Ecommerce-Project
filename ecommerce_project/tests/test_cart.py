import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from utils.credentials import VALID_USERNAME, VALID_PASSWORD

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()

@pytest.fixture
def login(driver):
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    return driver

def test_add_single_product(login):
    driver = login
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    product_page.add_product("sauce-labs-backpack")
    assert product_page.get_cart_count() == 1

    product_page.go_to_cart()
    assert cart_page.get_items_count() == 1

def test_add_multiple_products(login):
    driver = login
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    product_page.add_product("sauce-labs-backpack")
    product_page.add_product("sauce-labs-bike-light")
    assert product_page.get_cart_count() == 2

    product_page.go_to_cart()
    assert cart_page.get_items_count() == 2

def test_remove_product_from_cart(login):
    driver = login
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)

    product_page.add_product("sauce-labs-backpack")
    product_page.go_to_cart()
    assert cart_page.get_items_count() == 1

    cart_page.remove_product("sauce-labs-backpack")
    assert cart_page.get_items_count() == 0
