import time
from playwright.sync_api import Page


def test_goForward(page :Page):
    page.goto("http://google.com")
    time.sleep(3)
    page.goto("http://www.facebook.com")
    time.sleep(3)
    page.go_back()
    time.sleep(3)
    page.go_forward()
    time.sleep(3)
