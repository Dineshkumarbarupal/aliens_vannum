from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time
import json

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

url = "https://www.microsoft.com/en-in/"
driver.get(url)

# Inject hover highlight JS
hover_script = """
(function() {
  const infoBox = document.createElement('div');
  infoBox.id = 'infoBox';
  infoBox.style.position = 'fixed';
  infoBox.style.background = 'black';
  infoBox.style.color = 'white';
  infoBox.style.padding = '2px 6px';
  infoBox.style.borderRadius = '4px';
  infoBox.style.fontSize = '12px';
  infoBox.style.zIndex = '99999';
  document.body.appendChild(infoBox);

  window.currentHover = null;

  document.addEventListener('mousemove', (e) => {
    const el = e.target;
    if (window.currentHover && window.currentHover !== el) {
      window.currentHover.style.outline = '';
    }
    el.style.outline = '2px solid red';
    window.currentHover = el;

    infoBox.textContent = `<${el.tagName.toLowerCase()} class="${el.className}">`;
    infoBox.style.left = e.pageX + 10 + 'px';
    infoBox.style.top = e.pageY + 10 + 'px';
  });
})();
"""
driver.execute_script(hover_script)

print("✅ Hover highlighter activated.")
print("🖱️ Move mouse over any element you want to extract.")
print("⏳ Wait 5 seconds, then script will extract current hovered element.")

# Wait for user to hover
time.sleep(5)

# Get current hovered element from JS
element = driver.execute_script("return window.currentHover")

if element:
    html = element.get_attribute("outerHTML")
    print("\n✅ Extracted HTML:\n", html[:300], "...\n")

    # Extract computed CSS styles
    css_script = """
    var s = window.getComputedStyle(window.currentHover);
    var obj = {};
    for (var i = 0; i < s.length; i++) {
        var prop = s[i];
        obj[prop] = s.getPropertyValue(prop);
    }
    return obj;
    """
    css_styles = driver.execute_script(css_script)

    # Save HTML
    with open("element.html", "w", encoding="utf-8") as f:
        f.write(html)

    # Save CSS
    with open("element.css", "w", encoding="utf-8") as f:
        for k, v in css_styles.items():
            f.write(f"{k}: {v};\n")

    print("✅ Saved HTML → element.html")
    print("✅ Saved CSS  → element.css")
else:
    print("❌ No element detected. Please hover correctly and try again.")
