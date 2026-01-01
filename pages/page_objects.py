from pages import RegisterPage

class PageObjects:
    def __init__(self, page, config):
        self._page = page
        self._config = config

    @property
    def registerPage(self):
        return RegisterPage(self._page, self._config)
