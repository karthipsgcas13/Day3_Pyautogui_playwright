from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page() 

    # navigate to weather page
    page.goto("https://weather.com/en-IN/weather/today/l/INXX0004:1:IN")
    page.screenshot(path="weather.png")

    # click
    page.click("text=Hourly")
    page.screenshot(path="hourly.png")

    # typing
    page.fill("input[name='query']", "New Delhi")
    page.keyboard.press("Enter")
    page.screenshot(path="search.png")

    # waiting
    page.wait_for_selector("text=New Delhi, Delhi, India")
    page.screenshot(path="result.png")

    # extracting text
    print(page.title())
    browser.close()


