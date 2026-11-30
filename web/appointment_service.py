"""Appointment booking/verification shared by the Behave steps and the Robot Framework library."""
from datetime import date, timedelta

from utils import runtime_store
from utils.config_reader import Config
from utils.data_sources import get_comment_template
from utils.excel_reader import get_facility
from utils.logger import get_logger
from web.pages.cura_pages import CuraAppointmentPage, CuraConfirmationPage, CuraLoginPage

log = get_logger("appointment")


def build_expected(facility_name=None):
    """Expected confirmation details from the Excel row, DB comment template and stored name/ID."""
    stored = runtime_store.load()
    data = get_facility(facility_name)
    visit = (date.today() + timedelta(days=data.days_ahead)).strftime(Config.get("format", "date_format"))
    return data, {"facility": data.facility, "readmission": "Yes" if data.readmission else "No",
                  "program": data.program, "visit_date": visit,
                  "comment": get_comment_template().format(**stored)}


def login(driver):
    CuraLoginPage(driver).login()
    page = CuraAppointmentPage(driver)
    assert page.is_loaded(), "Login failed: appointment page not displayed"
    return page


def book(page, data, expected):
    log.info("Booking: %s", expected)
    page.book(data.facility, data.readmission, data.program, expected["visit_date"], expected["comment"])


def verify_confirmation(driver, expected):
    """Validate the confirmation page against what was entered; returns the page object."""
    confirmation = CuraConfirmationPage(driver)
    assert confirmation.is_loaded(), "Appointment confirmation page not displayed"
    actual = confirmation.details()
    assert actual == expected, f"Confirmation mismatch. expected={expected} actual={actual}"
    return confirmation
