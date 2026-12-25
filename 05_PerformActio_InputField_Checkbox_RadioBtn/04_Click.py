import pytest
from playwright.sync_api import Page,expect

def test_click(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    # 1st App
    startEle=page.locator("button.start")

    expect(startEle).to_have_text("START")
    startEle.click()
    page.wait_for_timeout(3000)

    stopEle=page.locator("button.stop")

    expect(stopEle).to_have_text("STOP")
    stopEle.click()
    page.wait_for_timeout(3000)

    # 2ed App

    startStopEle = page.locator("//button[text()='START' or text()='STOP']")

    expect(startEle).to_have_text("START")
    startEle.click()
    page.wait_for_timeout(3000)

    expect(stopEle).to_have_text("STOP")
    stopEle.click()
    page.wait_for_timeout(3000)




