from playwright.sync_api import Page,expect

def test_getByRole(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(5000)

    ele=page.get_by_role("heading",name='Automation Testing Practice')
    expect(ele).to_be_visible()