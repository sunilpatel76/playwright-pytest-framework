import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="function")
def browser(playwright_instance, request, config):
    browser = playwright_instance.chromium.launch(headless=config["headless"])
    context = browser.new_context(
        base_url=config["base_url"]
    )
    page = context.new_page()
    yield page
    context.close()
    browser.close()