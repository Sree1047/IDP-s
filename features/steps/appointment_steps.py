"""Steps for 03_appointment.feature (logic lives in web/appointment_service.py)."""
import allure
from behave import given, when, then

from web import appointment_service as service
from web.driver_factory import get_driver


@given("I am logged in to the CURA Healthcare service")
def login(context):
    context.appointment_page = service.login(get_driver(context))


@when("I book an appointment for the selected facility with the stored name and ID as comment")
def book(context):
    data, context.expected = service.build_expected(context.facility_name)
    service.book(context.appointment_page, data, context.expected)


@then("the appointment confirmation page shows the entered details")
def verify_confirmation(context):
    context.confirmation = service.verify_confirmation(context.driver, context.expected)


@then("a snapshot of the confirmation page is captured")
def snapshot(context):
    name = "confirmation_" + context.expected["facility"].split()[0]
    path = context.confirmation.screenshot(name)
    allure.attach.file(path, name=name, attachment_type=allure.attachment_type.PNG)
