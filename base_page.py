from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from custom_logger import LogGen

class BasePage:
    """The parent class for all pages."""
    log = LogGen.loggen()

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def do_click(self, by_locator):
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
            return bool(element)
        except:
            self.log.error(f"Element NOT visible: {by_locator}")
            return False

    # --- NEW METHODS ---

    def do_click_checkbox(self, by_locator):
        """Clicks a checkbox if it is not already selected."""
        element = self.wait.until(EC.visibility_of_element_located(by_locator))
        # FIX: used is_selected() instead of isSelected()
        if not element.is_selected():
            element.click()
            self.log.info(f"Checkbox checked: {by_locator}")
        else:
            self.log.info(f"Checkbox was already checked: {by_locator}")

    def switch_to_alert_and_accept(self):
        """Waits for an alert, retrieves text, and accepts it."""
        try:
            alert = self.wait.until(EC.alert_is_present())
            text = alert.text
            alert.accept()
            self.log.info(f"Alert handled. Text was: '{text}'")
            return text
        except Exception as e:
            self.log.error(f"Failed to handle alert: {e}")
            return None

    def switch_to_frame(self, by_locator):
        """Switches to an iframe specified by the locator."""
        frame_element = self.wait.until(EC.presence_of_element_located(by_locator))
        self.driver.switch_to.frame(frame_element)
        self.log.info(f"Switched to iframe: {by_locator}")

    def switch_to_default_content(self):
        """Switches back to the main document."""
        self.driver.switch_to.default_content()
        self.log.info("Switched back to default content")

    def switch_to_new_tab(self):
        """Switches to the last opened window/tab."""
        current_handles = self.driver.window_handles
        self.driver.switch_to.window(current_handles[-1])
        self.log.info(f"Switched to new tab: {self.driver.title}")

    def close_current_tab_and_switch_back(self):
        """Closes current tab and switches to the first handle."""
        self.driver.close()
        self.driver.switch_to.window(self.driver.window_handles[0])
        self.log.info("Closed tab and switched back to main window")