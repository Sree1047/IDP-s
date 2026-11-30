"""Steps for 01_user_api.feature (web table + REST API)."""
from behave import given, when, then

from api.users_api import UsersApi
from utils import runtime_store
from utils.logger import get_logger
from web.driver_factory import get_driver
from web.pages.webtables_page import WebTablesPage

log = get_logger("steps")


@given("I read the first name and last name from the first row of the web table")
def read_names(context):
    runtime_store.clear()  # start every run with fresh shared data
    page = WebTablesPage(get_driver(context))
    page.load()
    context.first_name, context.last_name = page.first_row_names()
    log.info("Web table name: %s %s", context.first_name, context.last_name)
    assert context.first_name and context.last_name, "First row names must not be empty"
    runtime_store.save(first_name=context.first_name, last_name=context.last_name)


@when("I fetch the users from all configured API pages")
def fetch_users(context):
    context.api = UsersApi()
    context.users = context.api.get_all_users()  # status code validated inside ApiClient
    assert context.users, "API returned no users"


@then("the name should not be present in any of the API responses")
def name_not_present(context):
    matches = [u for u in context.users
               if u.first_name == context.first_name and u.last_name == context.last_name]
    assert not matches, f"{context.first_name} {context.last_name} unexpectedly found in API: {matches}"


@when("I create a user through the POST API with that name")
def create_user(context):
    context.created = context.api.create_user(context.first_name, context.last_name)


@then("the user is created and its ID is stored and printed")
def store_id(context):
    created = context.created
    assert created.id, "POST response has no ID"
    assert created.first_name == context.first_name and created.last_name == context.last_name, \
        "POST response does not echo the request names"
    print(f"Created user ID: {created.id}")
    runtime_store.save(user_id=created.id)
