import time
from playwright.sync_api import Page,expect

def test_getByAltText(page : Page):
    page.goto("https://www.flipkart.com/")
    page.wait_for_timeout(3000)

    logo=page.get_by_alt_text("Image").nth(0)
    expect(logo).to_be_visible()
    page.wait_for_timeout(3000)