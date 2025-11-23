import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from utils.credentials import VALID_USERNAME, VALID_PASSWORD

# Fixture driver: khởi tạo trình duyệt
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()

# Fixture login: đăng nhập trước khi test
@pytest.fixture
def login(driver):
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    return driver

# Test sắp xếp sản phẩm theo tên (A-Z)
def test_sort_name_az(login):
    driver = login
    product_page = ProductPage(driver)

    
    product_page.sort_products("Name (A to Z)")


    names = product_page.get_product_names()

    
    assert names == sorted(names), "Products are not sorted by name A-Z"


def test_sort_price_low_to_high(login):
    driver = login
    product_page = ProductPage(driver)

    
    product_page.sort_products("Price (low to high)")

   
    prices = product_page.get_product_prices()

    
    assert prices == sorted(prices), "Products are not sorted by price low to high"
