from playwright.sync_api import Page
from utils.locator_loader import LocatorLoader


class BasePage:
    def __init__(self, page: Page, locators, config):
        self.page = page
        self.locators = locators
        self.config = config

    def _resolve(self, locator):
        locator_type = locator["type"]
        value = locator["id"]
        if locator_type == "css":
            return self.page.locator(value)
        elif locator_type == "xpath":
            return self.page.locator(f"xpath={value}")

        raise ValueError(f"Unsupported locator type: {locator_type}")

    def fill_section(self, section: str, subsection: str = None):
        section_data = self.locators[section]
        if subsection:
            section_data = section_data[subsection]

        for field, locator in section_data.items():
            if "id" in locator:
                value = locator.get("value")
                if value:
                    self._resolve(locator).fill(value)
                else:
                    self._resolve(locator).click()

    def fill(self, locator, value):
        self._resolve(locator).fill(value)

    def click(self, locator):
        self._resolve(locator).click()
