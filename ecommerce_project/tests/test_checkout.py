import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage

def test_checkout_process(login):
    driver = login

    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)
    overview_page = OverviewPage(driver)

    # Thêm sản phẩm
    product_page.add_product("sauce-labs-backpack")
    product_page.go_to_cart()

    # Checkout
    cart_page.go_to_checkout()

    # Chờ form checkout xuất hiện
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(checkout_page.FIRST_NAME)
    )

    # Điền thông tin user
    checkout_page.enter_user_info("John", "Doe", "12345")

    # Chờ nút Finish hiển thị và clickable
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(checkout_page.FINISH_BUTTON)
    )

    # Hoàn tất checkout
    checkout_page.finish_checkout()

    # Kiểm tra thanh toán hoàn tất
    assert overview_page.is_checkout_complete()
