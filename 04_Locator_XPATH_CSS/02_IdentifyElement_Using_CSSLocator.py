from playwright.sync_api import Page

def test_CssLocator(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #Enter Name
    page.locator("input#name").fill("Sanika")
    page.wait_for_timeout(3000)

    #Enter Email
    page.locator("input#email").fill("abc@gmail.com")
    page.wait_for_timeout(3000)

    # Enter Name
    page.locator("input[placeholder='Enter Phone']").fill("123456789")
    page.wait_for_timeout(3000)