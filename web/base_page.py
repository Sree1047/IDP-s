"""Reusable element-interaction library (event based waits only, with error logging)."""
import os
import time

from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils.config_reader import Config
from utils.logger import get_logger

log = get_logger("web")


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.get_int("waits", "explicit_timeout"))

    def open(self, url):
        log.info("Opening %s", url)
        self.driver.get(url)

    def _wait_for(self, condition, locator):
        try:
            return self.wait.until(condition(locator))
        except TimeoutException:
            log.error("Timed out waiting for %s on %s", locator, self.driver.current_url)
            raise
        except WebDriverException as exc:
            log.error("WebDriver error for %s: %s", locator, exc.msg)
            raise

    def visible(self, locator):
        return self._wait_for(EC.visibility_of_element_located, locator)

    def clickable(self, locator):
        return self._wait_for(EC.element_to_be_clickable, locator)

    def click(self, locator):
        self.clickable(locator).click()

    def js_click(self, locator):
        """Used where ads/overlays intercept native clicks (e.g. demoqa radio/checkbox labels)."""
        el = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", el)

    def type(self, locator, text):
        el = self.visible(locator)
        el.clear()
        el.send_keys(text)

    def text(self, locator):
        return self.visible(locator).text.strip()

    def value(self, locator):
        return self.visible(locator).get_attribute("value")

    def select_by_text(self, locator, text):
        Select(self.visible(locator)).select_by_visible_text(text)

    def switch_to_frame(self, locator):
        self.wait.until(EC.frame_to_be_available_and_switch_to_it(locator))

    def wait_for_url_contains(self, fragment):
        self.wait.until(EC.url_contains(fragment))

    def screenshot(self, name):
        folder = Config.path("screenshots")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"{name}_{int(time.time() * 1000)}.png")
        self.driver.save_screenshot(path)
        log.info("Screenshot saved: %s", path)
        return path

    @staticmethod
    def by_css(selector):
        return By.CSS_SELECTOR, selector
