import pytest
from playwright.sync_api import Page,expect

def test_checkbox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #Sunday Check Box
    #sundayCheck = page.locator("input#sunday")
    sundayCheck = page.get_by_label("sunday")

    #Check visibility & enabled/disable
    expect(sundayCheck).to_be_visible()
    expect(sundayCheck).to_be_enabled()

    #check checkbox by default should not check
    expect(sundayCheck).not_to_be_checked()

    #Check sunday Check Box
    sundayCheck.check()

    #check sunday check box
    expect(sundayCheck).to_be_checked()
    page.wait_for_timeout(3000)

