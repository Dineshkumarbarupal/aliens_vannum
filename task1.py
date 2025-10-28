from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# 🔹 Chrome setup
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)  # browser open rahe

driver = webdriver.Chrome(options=chrome_options)

# 🔹 Open any website
url = "https://www.google.com"
driver.get(url)

# 🔹 JavaScript inject karo
hover_script = """
(function() {
  const infoBox = document.createElement('div');
  infoBox.style.position = 'fixed';
  infoBox.style.background = 'black';
  infoBox.style.color = 'white';
  infoBox.style.padding = '2px 6px';
  infoBox.style.borderRadius = '4px';
  infoBox.style.fontSize = '12px';
  infoBox.style.zIndex = '99999';
  document.body.appendChild(infoBox);

  let last = null;

  document.addEventListener('mousemove', (e) => {
    const el = e.target;
    if (last && last !== el) {
      last.style.outline = '';
    }
    el.style.outline = '2px solid red';
    last = el;

    infoBox.textContent = `<${el.tagName.toLowerCase()} class="${el.className}">`;
    infoBox.style.left = e.pageX + 10 + 'px';
    infoBox.style.top = e.pageY + 10 + 'px';
  });
})();
"""

driver.execute_script(hover_script)

print("✅ Hover highlighter activated. Browser me move karo aur highlight dekho.")
