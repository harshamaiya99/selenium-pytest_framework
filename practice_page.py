from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from base_page import BasePage


class PracticePage(BasePage):
    # --- LOCATORS ---
    # 1. Forms
    FNAME_INPUT = (By.ID, "fname")
    EMAIL_INPUT = (By.CSS_SELECTOR, ".email-input")
    SUBMIT_BTN = (By.XPATH, "//button[@id='submit-btn']")
    MSG_TEXT = (By.ID, "msg")

    # 2. Dropdowns & Checkboxes
    CAR_SELECT = (By.ID, "car-select")
    TERMS_CHK = (By.ID, "terms")

    # 3. Explicit Waits
    DELAY_TRIGGER_BTN = (By.XPATH, "//button[contains(text(), 'Trigger Delay')]")
    DELAYED_TEXT = (By.ID, "delayed-text")

    # 4. Alerts
    ALERT_BTN = (By.ID, "alert-btn")

    # 5. iFrames
    IFRAME_ID = (By.ID, "iframe-example")
    INNER_BTN = (By.ID, "inner-btn")

    # 6. Windows
    NEW_TAB_LINK = (By.ID, "new-tab-link")

    # --- ACTIONS ---
    def __init__(self, driver):
        super().__init__(driver)

    # 1. Forms
    def fill_form(self, name, email):
        self.log.info("--> [Action] Filling Form")
        self.do_send_keys(self.FNAME_INPUT, name)
        self.do_send_keys(self.EMAIL_INPUT, email)
        self.do_click(self.SUBMIT_BTN)

    # 2. Dropdown & Checkbox
    def select_car_and_terms(self, car_name):
        self.log.info(f"--> [Action] Selecting Car: {car_name}")
        select = Select(self.driver.find_element(*self.CAR_SELECT))
        select.select_by_visible_text(car_name)

        self.log.info("--> [Action] Accepting Terms")
        self.do_click_checkbox(self.TERMS_CHK)

    # 3. Explicit Waits
    def test_explicit_wait_feature(self):
        self.log.info("--> [Action] Testing Explicit Wait")
        self.do_click(self.DELAY_TRIGGER_BTN)
        # Verify text appears (get_element_text waits internally)
        return self.get_element_text(self.DELAYED_TEXT)

    # 4. Alerts
    def test_alert_feature(self):
        self.log.info("--> [Action] Testing Alert")
        self.do_click(self.ALERT_BTN)
        return self.switch_to_alert_and_accept()

    # 5. iFrames
    def test_iframe_feature(self):
        self.log.info("--> [Action] Testing iFrame")
        self.switch_to_frame(self.IFRAME_ID)
        is_visible = self.is_element_visible(self.INNER_BTN)
        self.switch_to_default_content()  # Always go back!
        return is_visible

    # 6. Windows
    def test_window_feature(self):
        self.log.info("--> [Action] Testing New Window")
        self.do_click(self.NEW_TAB_LINK)
        self.switch_to_new_tab()

        title = self.driver.title
        url = self.driver.current_url

        self.close_current_tab_and_switch_back()
        return title, url