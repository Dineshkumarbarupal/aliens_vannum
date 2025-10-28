from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import json
import time

# ✅ Chrome setup
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

# ✅ Open website
url = "https://www.microsoft.com/en-in/"
driver.get(url)

# ✅ Inject JavaScript for hover + click capture
script = """
(function() {
  // Info box to show hovered element
  const infoBox = document.createElement('div');
  infoBox.id = 'infoBox';
  infoBox.style.position = 'fixed';
  infoBox.style.background = 'black';
  infoBox.style.color = 'white';
  infoBox.style.padding = '2px 6px';
  infoBox.style.borderRadius = '4px';
  infoBox.style.fontSize = '12px';
  infoBox.style.zIndex = '999999';
  document.body.appendChild(infoBox);

  window.currentHover = null;
  window.capturedHTML = null;
  window.capturedCSS = null;

  // 🧭 Highlight hovered element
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

  // 🖱️ On click: store element HTML + CSS
  document.addEventListener('click', (e) => {
    e.preventDefault(); // prevent default navigation
    const el = e.target;

    // HTML
    window.capturedHTML = el.outerHTML;

    // CSS (computed)
    const s = window.getComputedStyle(el);
    let css = '';
    for (let i = 0; i < s.length; i++) {
      const prop = s[i];
      const val = s.getPropertyValue(prop);
      css += `${prop}: ${val};\\n`;
    }
    window.capturedCSS = css;

    alert('✅ Element captured! You can now fetch HTML/CSS from Python.');
  });
})();
"""

driver.execute_script(script)

print("✅ Hover highlighter activated.")
print("🖱️ Click on any element to capture HTML and CSS.")
print("⏳ After clicking, press Enter here to save files...")

# Wait for user confirmation after click
# input("👉 Press Enter after clicking on desired element...")

# Get captured HTML and CSS
html = driver.execute_script("return window.capturedHTML;")
css = driver.execute_script("return window.capturedCSS;")

if html and css:
    with open("element.html", "w", encoding="utf-8") as f:
        f.write(html)

    with open("element.css", "w", encoding="utf-8") as f:
        f.write(css)

    print("✅ Saved HTML → element.html")
    print("✅ Saved CSS  → element.css")
else:
    print("❌ No element captured. Try again.")
