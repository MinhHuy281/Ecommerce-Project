from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage

class ProductPage(BasePage):
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def sort_products(self, criteria):
        select = Select(self.find(self.SORT_DROPDOWN))
        select.select_by_visible_text(criteria)

    def get_product_names(self):
        return [el.text for el in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def get_product_prices(self):
        return [float(el.text.replace("$", "")) 
                for el in self.driver.find_elements(*self.PRODUCT_PRICES)]

    def add_product(self, product_id):
        button = (By.ID, f"add-to-cart-{product_id}")
        self.click(button)

    def get_cart_count(self):
        if self.exists(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
    def add_product(self, product_id):
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def go_to_cart(self):
        self.click((By.ID, "shopping_cart_container"))