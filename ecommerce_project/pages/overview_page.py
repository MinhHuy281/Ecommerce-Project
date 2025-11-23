from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class OverviewPage(BasePage):
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def get_total(self):
        return self.get_text(self.TOTAL_LABEL)

    def get_complete_message(self):
        return self.get_text(self.COMPLETE_HEADER)
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def is_checkout_complete(self):
        return "THANK YOU" in self.get_text(self.COMPLETE_HEADER)# Locator cho thông báo checkout hoàn tất
    COMPLETE_MESSAGE = (By.CLASS_NAME, "complete-header")  # <- ví dụ, phải đúng với trang web

    def is_checkout_complete(self):
        return self.exists(self.COMPLETE_MESSAGE)