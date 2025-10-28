import tkinter as tk
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def start_extraction():
    url = url_entry.get().strip()
    if not url: # agar url nhi mila url varible ko to yha if statment chal jayegi
        status_label.config(text="⚠️ Please enter a valid URL!")
        return # yha par return lagana jaruri hai kyonki isake bina if statment kam nahi karegi
  
    status_label.config(text=f"🌐 Opening: {url} ...")
    root.update()  #yha is update ko likhane ka kaya matlab hai

    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(url)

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

      document.addEventListener('click', (e) => {
        e.preventDefault();
        const el = e.target;

        const htmlContent = el.outerHTML;
        const s = window.getComputedStyle(el);
        let css = '';
        for (let i = 0; i < s.length; i++) {
          const prop = s[i];
          const val = s.getPropertyValue(prop);
          css += prop + ": " + val + ";\\n";
        }

        const htmlBlob = new Blob([htmlContent], {type: "text/html"});
        const htmlUrl = URL.createObjectURL(htmlBlob);
        const a1 = document.createElement('a');
        a1.href = htmlUrl;
        a1.download = "element.html";
        a1.click();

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
    status_label.config(text="✅ Script injected! Hover and click elements in the browser to download HTML & CSS.")

# ------------------- GUI -------------------
root = tk.Tk()
root.title("HTML-CSS Extractor")
root.geometry("500x200")

tk.Label(root, text="🌐 Enter Website URL:", font=("Arial", 12)).pack(pady=10)
url_entry = tk.Entry(root, width=50, font=("Arial", 12))
url_entry.pack()

start_btn = tk.Button(root, text="Start Extraction", font=("Arial", 12), command=start_extraction)
start_btn.pack(pady=15)

status_label = tk.Label(root, text="", font=("Arial", 10), fg="green")
status_label.pack()


root.mainloop()
