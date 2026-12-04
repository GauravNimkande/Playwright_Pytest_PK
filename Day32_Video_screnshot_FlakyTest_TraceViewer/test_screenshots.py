from playwright.sync_api import sync_playwright, expect, Page, Playwright


def test_captureScreenshot(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://testautomationpractice.blogspot.com/")