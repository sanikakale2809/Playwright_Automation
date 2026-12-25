from playwright.sync_api import Page,expect

def test_RadioBtn(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(3000)

    #Male Radio Button
    male=page.locator("input#male")

    # check visibility & enabled/disable
    expect(male).to_be_visible()
    expect(male).to_be_enabled()

    #check radio button by default should not check
    expect(male).not_to_be_checked()

    #Check male radio Btn
    male.check()

    #check radio button check
    expect(male).to_be_checked()
    page.wait_for_timeout(3000)

    #Female Radio Button
    female=page.locator("input#female")

    # check visibility & enabled/disable
    expect(female).to_be_visible()
    expect(female).to_be_enabled()

    #check radio button by default should not check
    expect(female).not_to_be_checked()

    #Check male radio Btn
    female.check()

    #check radio button check
    expect(female).to_be_checked()
    expect(male).not_to_be_checked()
    page.wait_for_timeout(3000)
