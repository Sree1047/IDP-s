"""Page object for https://demoqa.com/webtables."""
from selenium.webdriver.common.by import By

from web.base_page import BasePage
from utils.config_reader import Config


class WebTablesPage(BasePage):
    FIRST_ROW_CELLS = (By.CSS_SELECTOR, "table tbody tr:first-child td")

    def load(self):
        self.open(Config.get("urls", "webtables"))
        self.visible(self.FIRST_ROW_CELLS)

    def first_row_names(self):
        """Return (first_name, last_name) from the first table row."""
        cells = self.wait.until(lambda d: d.find_elements(*self.FIRST_ROW_CELLS))
        return cells[0].text.strip(), cells[1].text.strip()
