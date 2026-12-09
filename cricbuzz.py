from playwright.sync_api import sync_playwright
from datetime import datetime

#get the score of the match
#go the cricbuzz site-->locate the score-->print the score-->screen shot
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com")

   # print("clicking on the live score link")
    page.get_by_role("link", name="Live Scores", exact=True).click()
    page.wait_for_load_state("networkidle")
    #print("navigated to the live score page")
    a = "a[href='/live-cricket-scores/151217/aus-vs-nz-1st-test-new-zealand-tour-of-australia-2026-27']"
    page.wait_for_selector(a)
    score = page.locator(a).first.inner_text()
    print("Live Score: ", score)
    page.screenshot(path="live_score.png")
    browser.close()