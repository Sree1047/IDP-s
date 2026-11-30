"""Behave hooks: browser lifecycle, failure screenshots, Allure attachments."""
import re

import allure
from allure_commons.types import AttachmentType

from utils.logger import get_logger

log = get_logger("hooks")


def before_all(context):
    # Browser comes from the command line: behave -D browser=edge
    context.browser = context.config.userdata.get("browser")
    context.facility_name = context.config.userdata.get("facility")


def before_scenario(context, scenario):
    context.driver = None  # created lazily by steps that need a browser


def after_step(context, step):
    if step.status.name in ("failed", "error"):
        log.error("Step failed: %s | %s", step.name, step.exception)
        driver = getattr(context, "driver", None)
        if driver is not None:
            from web.base_page import BasePage
            safe = re.sub(r"[^A-Za-z0-9_-]", "_", step.name)[:40]
            path = BasePage(driver).screenshot("FAILED_" + safe)
            with open(path, "rb") as f:
                allure.attach(f.read(), name="failure", attachment_type=AttachmentType.PNG)


def after_scenario(context, scenario):
    if getattr(context, "driver", None) is not None:
        context.driver.quit()
        context.driver = None
