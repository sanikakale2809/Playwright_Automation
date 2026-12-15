import time
from playwright.sync_api import Playwright

def test_getTitle(page : Page):
    page.goto("https://google.com")
    pageTitle=page.title()
    print("Title of the page is : ", pageTitle)
    time.sleep(5)