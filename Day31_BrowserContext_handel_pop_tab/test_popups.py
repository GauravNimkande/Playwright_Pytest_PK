from playwright.sync_api import sync_playwright, expect, Page, Playwright


def test_handelpopups(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    page.goto("https://testautomationpractice.blogspot.com/2018/09/automation-form.html")

    page.on("popup",lambda popup:popup.wait_for_load_state())
    page.locator("#PopUp").click()

    page.wait_for_timeout(5000)

    all_pages=context.pages
    print("Total number of pages:",len(all_pages))

    #capture url of all popups
    for pw in all_pages:
        print("Popup/pages url ==> ",pw.url)
        title=pw.title()
        if "playwright" in title:
            pw.locator(".getStarted_Sjon").click()
            expect(pw).to_have_title("Installation | Playwright")
            pw.close()

