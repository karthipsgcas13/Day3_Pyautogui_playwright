from playwright.sync_api import sync_playwright
from datetime import datetime

print("starting the playwright script")
print("script started at: ", datetime.now())

#Daily weather Report bot
#chromium -->weather site-->extract the report-->screen shot-->final text file-->
with sync_playwright() as playwright:  
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page() 

    # navigate to weather page
    print("navigating to weather page")
    page.goto("https://www.accuweather.com/en/in/bengaluru/204108/hourly-weather-forecast/204108")
    loading_time = page.wait_for_load_state("networkidle")
    page.screenshot(path="weather.png")

    # extracting weather report
    print("extracting weather report")
    weather_report = page.inner_text("div[class='CurrentConditions--primary--2SVPh']")
    print("Weather Report: ", weather_report)

    #saving the weather report to a text file
    print("saving the weather report to a text file")
    with open("weather_report.txt", "w") as file:
        file.write(weather_report)

    #closing the browser
    print("closing the browser")
    browser.close()


   