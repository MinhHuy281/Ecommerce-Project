from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC  # <-- thêm dòng này
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def enter_user_info(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def finish_checkout(self):
        # Chờ nút hiển thị và clickable trước khi click
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON))
        self.click(self.FINISH_BUTTON)

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
