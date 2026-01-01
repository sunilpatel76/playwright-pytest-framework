import pytest
from pages.register_page import RegisterPage
from pages.page_objects import PageObjects


@pytest.mark.smoke
def test_account_register(browser, config):
    browser.goto("/account/register")

    register = RegisterPage(browser, config)
    register.create_account()
    assert browser.url.endswith("/account/register")

@pytest.mark.ui
def test_me(browser, page_objects):
    browser.goto("/account/register")
    page_objects.registerPage.create_account()
    assert browser.url.endswith("/account/register")