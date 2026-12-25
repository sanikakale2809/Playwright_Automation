from playwright.sync_api import Page,expect

def test_SingleSlectable_Listbox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com")
    page.wait_for_timeout(3000)

    # print("-----1: 3 diff ways to select option (Text, value, index)-------")
    country = page.locator("select#country")

    # 1.1 Select option -> #Text
    country.select_option("India")
    page.wait_for_timeout(3000)
    country.select_option(label="Canada")
    page.wait_for_timeout(3000)

    # 1.2 Select option -> #value
    country.select_option("india")
    page.wait_for_timeout(3000)

    # 1.3 Select option -> Index  (starts with zero)
    country.select_option(index=5)
    page.wait_for_timeout(3000)

    print("-----1:Count total no of option--------")
    allOptions = page.locator("#country>option")
    cnt = allOptions.count()
    print("Total options : ", cnt)
    assert cnt == 10  # pytest verification

    expect(allOptions).to_have_count(10)                    #PW verification


    print("-----2:print all option text----------")
    alltext=allOptions.all_text_contents()
    #print all options
    for eachOptionTest in alltext:
        print(eachOptionTest.strip())

    page.wait_for_timeout(3000)



