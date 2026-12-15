import time
from playwright.sync_api import Page, expect


def test_getByTitle(page :Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html#")
    time.sleep(3)

    ele=page.get_by_title("Home Page Link")
    expect(ele).to_have_text("Home")

    ele1=page.get_by_title("Tooltip text")
    expect(ele1).to_have_text("This text has a tooltip")

    time.sleep(3)