from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = "remove-{}"

    def get_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def remove_product(self, product_id):
        button = (By.ID, self.REMOVE_BUTTON.format(product_id))
        self.click(button)
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)