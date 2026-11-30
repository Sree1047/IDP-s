"""Steps for 02_frames.feature."""
from behave import given, when, then

from utils import runtime_store
from web.driver_factory import get_driver
from web.pages.frames_page import FramesPage


@given("I open the frames page")
def open_frames(context):
    context.frames = FramesPage(get_driver(context))
    context.frames.load()


@when("I enter the stored ID in the frame text box")
def enter_id(context):
    context.user_id = runtime_store.load()["user_id"]
    context.frames.enter_text_in_frame(context.user_id)


@then('the frame text box contains the text "{text}"')
def verify_text(context, text):
    assert context.frames.text_in_frame() == text, "Frame text box value mismatch"


@then("the frame text box contains the stored ID")
def verify_id(context):
    assert context.frames.text_in_frame() == context.user_id, "Frame text box value mismatch"
    context.frames.leave_frame()
