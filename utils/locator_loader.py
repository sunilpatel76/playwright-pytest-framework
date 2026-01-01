import yaml


class LocatorLoader:
    def __init__(self, page_name: str):
        path = f"config/locators/{page_name}.yaml"
        with open(path) as f:
            self.locators = yaml.safe_load(f)

    def get(self, *keys):
        locator = self.locators
        for key in keys:
            locator = locator[key]
        return locator["type"], locator["value"]
