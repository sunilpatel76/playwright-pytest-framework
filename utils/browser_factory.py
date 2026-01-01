from playwright.sync_api import sync_playwright


def launch_chrome_browser(playwright, config):
    browser = playwright.chromium.launch(headless=config["headless"])
    context = browser.new_context(base_url=config["base_url"])
    page = context.new_page()
    page.wait_for_timeout(1000)
    return browser, context, page
