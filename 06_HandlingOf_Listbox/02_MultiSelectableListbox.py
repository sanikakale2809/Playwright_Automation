from playwright.sync_api import Page,expect
import pytest


def test_MultiSelectableListbox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com")
    page.wait_for_timeout(3000)

    colors = page.locator("select#colors")

    # 3 ways to select option (Text/label, value, index)
    # 1.1 Select option -> #Text or label
    colors.select_option(["Red","Green"])
    page.wait_for_timeout(3000)


    # 1.2 Select option -> #Value
    colors.select_option(["blue"])
    page.wait_for_timeout(3000)

    # 1.3 Select option -> Index  (starts with zero)
    colors.select_option(index=[4,5])

    page.wait_for_timeout(3000)