"""Robot Framework keyword library reusing the framework's API, data and web layers."""
from robot.libraries.BuiltIn import BuiltIn

from api.users_api import UsersApi
from utils import runtime_store
from utils.config_reader import Config
from utils.excel_reader import read_facilities
from web import appointment_service as service
from web.driver_factory import create_driver


class CapstoneLibrary:
    # ---- configuration / test data (nothing hardcoded in the .robot file) ----
    def get_config_value(self, section, key):
        return Config.get(section, key)

    def get_facility_names(self):
        """Facility names from the Excel file, used to drive the appointment test data."""
        return [f.facility for f in read_facilities()]

    # ---- browser ----
    def open_framework_browser(self, browser, url="about:blank"):
        """Open the browser through the framework's driver factory (popup-free options) and
        register it with SeleniumLibrary so the normal Selenium keywords work on it."""
        driver = create_driver(browser)
        BuiltIn().get_library_instance("SeleniumLibrary").register_driver(driver, alias=None)
        driver.get(url)

    # ---- API ----
    def fetch_all_users(self):
        """Return the number of users fetched (status codes validated) from the configured pages."""
        self._users = UsersApi().get_all_users()
        return len(self._users)

    def name_should_not_be_in_api_users(self, first_name, last_name):
        matches = [u for u in self._users if u.first_name == first_name and u.last_name == last_name]
        if matches:
            raise AssertionError(f"{first_name} {last_name} found in API response")

    def create_user_and_store_id(self, first_name, last_name):
        created = UsersApi().create_user(first_name, last_name)
        if not created.id:
            raise AssertionError("POST response has no ID")
        print(f"Created user ID: {created.id}")
        runtime_store.save(first_name=first_name, last_name=last_name, user_id=created.id)
        return created.id

    # ---- CURA appointment (uses the browser opened by SeleniumLibrary) ----
    def book_and_verify_appointment(self, facility_name):
        """Login, book for the facility, validate the confirmation page and take its snapshot."""
        driver = BuiltIn().get_library_instance("SeleniumLibrary").driver
        data, expected = service.build_expected(facility_name)
        page = service.login(driver)
        service.book(page, data, expected)
        confirmation = service.verify_confirmation(driver, expected)
        return confirmation.screenshot("robot_confirmation_" + facility_name.split()[0])
