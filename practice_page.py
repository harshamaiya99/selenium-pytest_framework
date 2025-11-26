from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from base_page import BasePage


class PracticePage(BasePage):
    # --- LOCATORS ---
    FNAME_INPUT = (By.ID, "fname")
    EMAIL_INPUT = (By.CSS_SELECTOR, ".email-input")
    SUBMIT_BTN = (By.XPATH, "//button[@id='submit-btn']")
    CAR_SELECT = (By.ID, "car-select")

    # --- ACTIONS ---
    def __init__(self, driver):
        super().__init__(driver)

    def fill_form(self, name, email):
        self.log.info("--> Starting Form Fill action")
        self.do_send_keys(self.FNAME_INPUT, name)
        self.do_send_keys(self.EMAIL_INPUT, email)
        self.do_click(self.SUBMIT_BTN)
        self.log.info("--> Form Submitted Successfully")

    def select_car(self, car_name):
        self.log.info(f"--> Selecting car: {car_name}")
        select = Select(self.driver.find_element(*self.CAR_SELECT))
        select.select_by_visible_text(car_name)