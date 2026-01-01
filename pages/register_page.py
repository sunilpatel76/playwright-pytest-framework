from pages.base_page import BasePage
from utils.locator_loader import LocatorLoader

class RegisterPage(BasePage):
    def __init__(self, page, config):
        locators = LocatorLoader("register").locators
        super().__init__(page, locators, config)

    def create_account(self):
        self.fill_section("register", "create_account")
        self.page.wait_for_timeout(2000)
        