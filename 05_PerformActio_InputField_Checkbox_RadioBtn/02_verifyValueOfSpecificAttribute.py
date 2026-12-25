import pytest
from _pytest import assertion
from playwright.sync_api import Page, expect


def test_verifyValueOfSpecificAttribute(page :Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    name=page.locator("input#name")

    #Check attr value of element
    expect(name).to_have_attribute("maxlength","15")           #  PW assertion

    # get any attribute value
    length=name.get_attribute("maxlength")
    print("maxlength:",length)
    assert length== "15"                                          # Pytest Assert

    page.wait_for_timeout(3000)

    # #In PW python we are not going use pytest assertion
    # #will use PW assertion
    # #in selenium -python  we prefer to use pytest assertion
    # # PW with python assertion provided only on locators, but not the value
