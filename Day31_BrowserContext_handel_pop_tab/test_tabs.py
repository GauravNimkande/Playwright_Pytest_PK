from playwright.sync_api import sync_playwright, expect, Page, Playwright


def test_hande_tabs(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    parentpage=context.new_page()

    parentpage.goto("https://testautomationpractice.blogspot.com/2018/09/automation-form.html")

    # register event befor clicking on tab
    parentpage.on("page",lambda page: page.wait_for_load_state())
    parentpage.locator("button:has-text('New Tab')").click()
    parentpage.wait_for_timeout(4000)

    numberOfPages=context.pages

    print("numberOfPages:",len(numberOfPages))

    print("Title of the parent page==> ",numberOfPages[0].title())
    print("Title of the child page==> ", numberOfPages[1].title())

    childpage=numberOfPages[1].url
    print("childpage==> ",childpage)
