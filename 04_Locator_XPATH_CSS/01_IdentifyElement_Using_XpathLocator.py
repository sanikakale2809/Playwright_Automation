
from playwright.sync_api import Page

def test_XpathLocator(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #Enter Name
    page.locator("//input[@id='name']").fill("Sanika")
    page.wait_for_timeout(3000)

    #Enter Email
    page.locator("//input[@placeholder='Enter EMail']").fill("sanika@gmail.com")
    page.wait_for_timeout(3000)

    #Enter Phone
    page.locator("//input[@id='phone']").fill("1234567898")
    page.wait_for_timeout(3000)