"""Page object for https://demo.automationtesting.in/Frames.html (single iframe tab)."""
from selenium.webdriver.common.by import By

from web.base_page import BasePage
from utils.config_reader import Config


class FramesPage(BasePage):
    FRAME = (By.ID, "singleframe")
    TEXT_BOX = (By.CSS_SELECTOR, "input[type='text']")

    def load(self):
        self.open(Config.get("urls", "frames"))

    def enter_text_in_frame(self, text):
        self.switch_to_frame(self.FRAME)
        self.type(self.TEXT_BOX, text)

    def text_in_frame(self):
        return self.value(self.TEXT_BOX)

    def leave_frame(self):
        self.driver.switch_to.default_content()
