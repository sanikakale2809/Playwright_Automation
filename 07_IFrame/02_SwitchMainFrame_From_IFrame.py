from playwright.sync_api import Page


def test_switchtoIframe(page: Page):
    page.goto("https://www.w3schools.com/js/tryit.asp?filename=tryjs_myfirst")
    page.wait_for_timeout(3000)

    # Locate frame address/ switch to frame
    framePage = page.frame_locator("//iframe[@id='iframeResult']")

    # click on frame element- click me to display date & time button
    framePage.locator("//button[contains(text(),'Click me')]").click()
    page.wait_for_timeout(3000)

    # Perform action on main page element
    page.locator("//a[@id='menuButton']").click()
    page.wait_for_timeout(3000)