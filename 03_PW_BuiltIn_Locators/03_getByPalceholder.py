import time
from playwright.sync_api import Page

def test_getByPalceholder(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(2000)

    #Enter Name
    page.get_by_placeholder("Enter Name").fill("Sanika")
    page.wait_for_timeout(2000)

    #Enter Email
    page.get_by_placeholder("Enter Email").fill("sanika@gmail.com")
    page.wait_for_timeout(2000)
    page.close()
