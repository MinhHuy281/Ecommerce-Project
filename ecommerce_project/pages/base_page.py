from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class BasePage:

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        """Tìm và trả về WebElement, chờ presence"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        """Click element khi nó clickable"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type(self, locator, text):
        """Nhập text vào input, clear trước"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Lấy text của element"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def exists(self, locator):
        """Trả về True nếu element tồn tại, False nếu không"""
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def wait_for_invisible(self, locator, timeout=10):
        """Chờ element biến mất"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_visible(self, locator, timeout=10):
        """Chờ element hiển thị"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False
