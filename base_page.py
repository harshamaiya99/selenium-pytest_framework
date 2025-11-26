from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from custom_logger import LogGen  # Import the logger

class BasePage:
    """The parent class for all pages."""

    # Initialize the logger once for the class
    log = LogGen.loggen()

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def do_click(self, by_locator):
        # We now log actions instead of printing them
        # self.log.info(...) writes to the file
        self.wait.until(EC.visibility_of_element_located(by_locator)).click()
        self.log.info(f"Clicked element: {by_locator}")

    def do_send_keys(self, by_locator, text):
        element = self.wait.until(EC.visibility_of_element_located(by_locator))
        element.clear()
        element.send_keys(text)
        self.log.info(f"Typed '{text}' into: {by_locator}")

    def get_element_text(self, by_locator):
        element = self.wait.until(EC.visibility_of_element_located(by_locator))
        text = element.text
        self.log.info(f"Captured text '{text}' from: {by_locator}")
        return text

    def is_element_visible(self, by_locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(by_locator))
            self.log.info(f"Element visible: {by_locator}")
            return bool(element)
        except:
            self.log.error(f"Element NOT visible: {by_locator}")
            return False