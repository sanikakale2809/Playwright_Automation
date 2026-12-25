import pytest
from playwright.sync_api import Page,expect

def test_InputField(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    name=page.locator("input#name")

    #Check visibility / presence of element
    expect(name).to_be_visible()

    #Enable or not
    expect(name).to_be_enabled()

    #Fill Value
    name.fill("Sanika")
    page.wait_for_timeout(3000)

    #get value from InputField
    valueFromInputField = name.input_value()
    print(valueFromInputField)
    page.wait_for_timeout(3000)