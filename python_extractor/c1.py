from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://www.wikipedia.org/")
    html = page.content()
    print(html[0:])
    browser.close()

    with open("html1.html", "w", encoding="utf-8") as file:
        file.write(html[0:])



