from playwright.sync_api import sync_playwright, expect, Page, Playwright


def test_captureVideo(playwright: Playwright):
    browser=playwright.chromium.launch(headless=False)
    context=browser.new_context(
        record_video_dir="videos/",
        record_video_size={"width": 1024, "height": 768},
    )
    page=context.new_page()

    page.goto("https://testautomationpractice.blogspot.com/")

    pointmebtn = page.locator("button[class='dropbtn']")
    pointmebtn.hover()
    page.wait_for_timeout(2000)
    laptop = pointmebtn.locator(
        ".dropdown-content a:nth-child(2)")  # alos we can use direct css ".dropdown-content a:nth-child(2)"
    laptop.hover()

    # for right click
    laptop.click(button="right")

    page.wait_for_timeout(3000)

    context.close()
    browser.close()
