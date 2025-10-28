from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# ✅ Chrome setup
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

# ✅ Open website
url = "https://www.microsoft.com/en-in/"
driver.get(url)

# ✅ Inject script for hover, click, and download
script = """
(function() {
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

  // 🧭 Hover highlight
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

  // 🖱️ On click: capture + trigger download
  document.addEventListener('click', (e) => {
    e.preventDefault();
    const el = e.target;

    const htmlContent = el.outerHTML;

    // extract computed CSS
    const s = window.getComputedStyle(el);
    let css = '';
    for (let i = 0; i < s.length; i++) {
      const prop = s[i];
      const val = s.getPropertyValue(prop);
      css += prop + ": " + val + ";\\n";
    }

    // HTML download
    const htmlBlob = new Blob([htmlContent], {type: "text/html"});
    const htmlUrl = URL.createObjectURL(htmlBlob);
    const a1 = document.createElement('a');
    a1.href = htmlUrl;
    a1.download = "element.html";
    a1.click();

    // CSS download
    const cssBlob = new Blob([css], {type: "text/css"});
    const cssUrl = URL.createObjectURL(cssBlob);
    const a2 = document.createElement('a');
    a2.href = cssUrl;
    a2.download = "element.css";
    a2.click();

    alert("✅ HTML and CSS files downloading...");
  });
})();
"""

driver.execute_script(script)
print("✅ Script injected. Hover over any element and click to download its HTML + CSS.")
