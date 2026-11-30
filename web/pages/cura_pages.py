"""CURA Healthcare pages: login, appointment form, confirmation."""
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from web.base_page import BasePage
from utils.config_reader import Config


class CuraLoginPage(BasePage):
    MAKE_APPT_BTN = (By.ID, "btn-make-appointment")
    USERNAME = (By.ID, "txt-username")
    PASSWORD = (By.ID, "txt-password")
    LOGIN_BTN = (By.ID, "btn-login")

    def login(self):
        self.open(Config.get("urls", "cura"))
        self.click(self.MAKE_APPT_BTN)
        self.type(self.USERNAME, Config.get("credentials", "cura_username"))
        self.type(self.PASSWORD, Config.get("credentials", "cura_password"))
        self.click(self.LOGIN_BTN)


class CuraAppointmentPage(BasePage):
    HEADER = (By.CSS_SELECTOR, "#appointment h2")
    FACILITY = (By.ID, "combo_facility")
    READMISSION = (By.ID, "chk_hospotal_readmission")
    VISIT_DATE = (By.ID, "txt_visit_date")
    COMMENT = (By.ID, "txt_comment")
    BOOK_BTN = (By.ID, "btn-book-appointment")
    DATE_PICKER = (By.CSS_SELECTOR, ".datepicker-dropdown")
    PROGRAMS = {"medicare": "radio_program_medicare", "medicaid": "radio_program_medicaid",
                "none": "radio_program_none"}

    def is_loaded(self):
        return "Make Appointment" in self.text(self.HEADER)

    def book(self, facility, readmission, program, visit_date, comment):
        self.select_by_text(self.FACILITY, facility)
        if readmission != self.driver.find_element(*self.READMISSION).is_selected():
            self.click(self.READMISSION)
        self.js_click((By.ID, self.PROGRAMS[program.lower()]))
        self.type(self.VISIT_DATE, visit_date)
        self.driver.find_element(*self.VISIT_DATE).send_keys(Keys.TAB)  # leaving the field closes the date picker
        self.wait.until(EC.invisibility_of_element_located(self.DATE_PICKER))
        self.type(self.COMMENT, comment)
        self.js_click(self.BOOK_BTN)  # native click is swallowed in Chrome after the date picker closes


class CuraConfirmationPage(BasePage):
    HEADER = (By.CSS_SELECTOR, "#summary h2")
    FIELDS = {"facility": (By.ID, "facility"), "readmission": (By.ID, "hospital_readmission"),
              "program": (By.ID, "program"), "visit_date": (By.ID, "visit_date"),
              "comment": (By.ID, "comment")}

    def is_loaded(self):
        self.wait_for_url_contains("summary")
        return "Appointment Confirmation" in self.text(self.HEADER)

    def details(self):
        return {key: self.text(loc) for key, loc in self.FIELDS.items()}
