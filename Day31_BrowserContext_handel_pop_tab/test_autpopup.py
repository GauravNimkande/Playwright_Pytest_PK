from tkinter import dialog
from tokenize import tabsize

import pytest
from playwright.sync_api import sync_playwright, expect, Page, Playwright

#  Important notes
#  +++ types of event +++
#  aleart/dialogs ---> dialog
# download Files ---> download
# popups --->  Popup
# tabs   ---> tab


#https://the-internet.herokuapp.com/basic_auth

@pytest.mark.skip
def test_autopopup(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")

    #page.goto("https://the-internet.herokuapp.com/basic_auth")

    page.wait_for_load_state()

    expect(page.locator("text=Congratulations")).to_be_visible()

    page.wait_for_timeout(3000)

# We are passing uasername and password in the context
def test_autopopup_context(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context(http_credentials={"username":"admin","password":"admin"})
    page=context.new_page()

    page.goto("https://testautomationpractice.herokuapp.com/")

