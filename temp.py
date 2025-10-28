# import tkinter as tk


# def start():
#     url = Url_Entry.get().strip()
    
#     if not url:
#         status_label.config(text="Please Enter Valid URL")
#         return

#     status_label.config(text="Button press")
#     pass

# root = tk.Tk()
# root.title("My GUI")
# root.geometry("500x500")

# tk.Label(root, text='Hi" this is label', font=("Arial", 12)).pack(pady=10) #isme pady=10 ka matalb top to bottum aliganment se hai

# Url_Entry = tk.Entry(root, width=50, font=("Arial", 12))
# Url_Entry.pack()  # ise likhana jaruri hai

# start_button = tk.Button(root, text='start btn', command=start)
# start_button.pack(pady=15)

# status_label = tk.Label(root,text="", font=("Arial", 12), fg="green")
# status_label.pack()
# root.mainloop() # yha likhana jaruri hai code ke end me iske bina chal nhi sakata





# from PyQt5.QtWebEngineWidgets import QWebEngineView
# from PyQt5.QtWebChannel import QWebChannel
# from PyQt5.QtWidgets import QApplication
# import sys

# class Bridge:
#     def capture(self, html, css):
#         with open("element.html", "w", encoding="utf-8") as f:
#             f.write(html)
#         with open("element.css", "w", encoding="utf-8") as f:
#             f.write(css)
#         print("✅ Saved element.html and element.css")

# app = QApplication(sys.argv)
# view = QWebEngineView()
# channel = QWebChannel()
# bridge = Bridge()
# channel.registerObject("bridge", bridge)
# view.page().setWebChannel(channel)

# js = """
# new QWebChannel(qt.webChannelTransport, function(channel) {
#   let bridge = channel.objects.bridge;

#   document.body.addEventListener("mouseover", e => {
#     e.target.style.outline = "2px solid red";
#   });

#   document.body.addEventListener("click", e => {
#     e.preventDefault();
#     let html = e.target.outerHTML;
#     let styles = getComputedStyle(e.target);
#     let css = "";
#     for (let i = 0; i < styles.length; i++) {
#       css += styles[i] + ":" + styles.getPropertyValue(styles[i]) + ";\\n";
#     }
#     bridge.capture(html, css);
#     alert("Captured!");
#   });
# });
# """

# view.loadFinished.connect(lambda: view.page().runJavaScript(js))
# view.load("https://example.com")
# view.show()
# sys.exit(app.exec_())



# yha normal python code(synchronous) code hai.

# import time

# print("Task 1 start")
# time.sleep(3)            # yha 3 second tak wait karta hai fir aage wala code chalata hai.
# print("Task 1 done")

# print("Task 2 start")


# Asynchronous programing ka matlab ek kam ke rukane ka intejar kiye bina dusara kam start kar dena.
# python me yha kam  Acync or Await keyword se hota hai.

# async = function ko asynchronous banata hai.
# await = kisi asyc program ka wait karta hai (bina pure program ko roke).


# bina async/await ke program
# import time

# def task():
#     print("Task start")
#     time.sleep(3)
#     print("Task done")

# print("Before task")
# task()
# print("After task")


# import asyncio

# async def task():
#     print("Task start")
#     await asyncio.sleep(3) # yha sirf usi function ko rokata hai baki sab background me chalate rahate hai.
#     print("Task done")

# async def main():
#     print("Before task")
#     await task()
#     print("After task")

# asyncio.run(main())


# await keyword sirf unhi function ke sath use hota hai jo async function ho.


# import time

# def download(file):
#     print(f" downloading  {file}....")
#     time.sleep(3)
#     print(f"{file} downloaded")

# def main():
#     download("file 1")
#     download("file 2")
#     download("file 3")
#     download("file 4")
    
# main()


# import asyncio

# async def download(file):
#     print(f"downloading {file}")
#     await asyncio.sleep(3)
#     print(f'{file} dowloaded')

# async def main():
#     await asyncio.gather(
#         download("file 1"),
#         download("file 2"),
#         download("file 3"),
#         download("file 4")
#     )

# asyncio.run(main())





# yha try kar raha hu playwright se browser ko open karne ki

# from playwright.async_api import async_playwright

# page = None
# async def setup_browser(self):        # is function me async or await ka use karna importent hai kyonki iske bina chromium kam nho karta.
#     playwright = await async_playwright().start()
#     browser = await playwright.chromium.launch(
#         headless=False,
#         args=['--disable-web-security']
#     )
#     context = browser.new_context(
#         user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
#     )
 
#     page = await context.new_page()
#     return playwright

# async def start_extraction(self, url):
#     playwright = await setup_browser()

#     await page.goto()

# yha code error dega kyonki cssutils me modern css kam nhi karti hai or error deti hai.
# import cssutils
# css = "div {display:flex;, background-size:cover;}"
# sheet = cssutils.parseString(css)

# import cssutils
# import logging
# cssutils.log.setLevel(logging.CRITICAL)  # Isase jo invailid css ka error hai vo nhi aayega.

# css = "div{display:flex; , background-size:cover;}"
# sheet = cssutils.parseString(css)
# print(sheet)


# logging ka use program ki info jaise "Start huaa ya nhi, Error kyo aaya, Program kaha par ataka" 
# import logging

# # Logging setup
# logging.basicConfig(filename='app.log', level=logging.INFO)

# logging.info("Program start ho gaya.")
# logging.warning("Yeh ek warning message hai.")
# logging.error("Kuch error aa gaya hai.")


# import logging 
# logging.basicConfig(filename='app.log', level=logging.INFO)
# logging.info('Program start ho gaya.')
# logging.warning("yeh ek warning message dega.")
# logging.error("Kuch error aa gya hai.")


# import logging

# logging.basicConfig(
#     filename='back_account_log.txt',
#     level=logging.INFO,
#     format= '%(asctime)s - %(levelname)s - %(message)s'
# )

# balance = 100
# def menu():
#     print("Enter 1 for Deposit.")
#     print('Enter 2 for Withdraw.')
#     print('Enter 3 for Exit.')

# def deposit():
#     global balance
#     amount = int(input('Enter your deposit amount:'))
#     balance += amount
#     logging.info(f"Deposited : {amount}, New balance: {balance}")

# def withdraw():
#     global balance
#     amount = int(input('Enter your withdraw amount:'))
#     if balance < amount:
#         logging.error(f'Failed withdrow {amount} balance {balance}')

#     else:
#         balance -= amount
#         logging.info(f'Withdraw: {amount}, Balance: {balance}')

# def main():
#     menu()
#     while True:
#         choise = int(input('Enter your choise:'))
#         if choise == 1:
#             deposit()
#         elif choise == 2:
#             withdraw()
#         else:
#             break


# if __name__=='__main__':
#     main()




            #  Yha templete asynchronoys programing  ka hai jo documentention se uthaya hai.

# import asyncio
# from playwright.async_api import async_playwright, Playwright
# from time import sleep

# async def run(playwright: Playwright):
#     chromium = playwright.chromium # or "firefox" or "webkit".
#     browser = await chromium.launch(
#         headless=False
#     )
#     page = await browser.new_page()
#     await page.goto("https://www.google.com/travel/?dest_src=al&authuser=0")
#     # other actions...
#     sleep(10)
#     await browser.close()

# async def main():
#     async with async_playwright() as playwright:
#         await run(playwright)
# asyncio.run(main())

# yha synchronouse programing ka example hai.
# from playwright.sync_api import sync_playwright, Playwright
# from time import sleep
# def run(playwright: Playwright):
#     chromium = playwright.chromium # or "firefox" or "webkit".
#     browser = chromium.launch(
#         headless=False
#     )

#     page = browser.new_page()
#     page.goto("https://www.google.com/travel/?dest_src=al&authuser=0")
#     # other actions...
#     sleep(10)
#     browser.close()

# with sync_playwright() as playwright:
#     run(playwright)


# yha code pyqt5 me browser jaise view create karta hai isme webkit ya blink ka use huaa hai page ko render karne ke liye.
# from PyQt5.QtWebEngineWidgets import QWebEngineView
# from PyQt5.QtWidgets import QApplication
# from PyQt5.QtCore import QUrl
# import sys

# app = QApplication(sys.argv)

# browser = QWebEngineView()
# browser.load(QUrl("https://www.wikipedia.org"))
# browser.show()

# sys.exit(app.exec_())

# #              Yha templete asynchronoys programing  ka hai jo documentention se uthaya hai.

# import asyncio
# from playwright.async_api import async_playwright, Playwright
# from time import sleep

# async def run(playwright: Playwright):
#     chromium = playwright.chromium # or "firefox" or "webkit".
#     browser = await chromium.launch(   # isme await ka matalab is kam ko hone do bina dusre ko block kiye.
#         headless=False
#     )
#     page = await browser.new_page()
#     await page.goto("https://www.google.com/travel/?dest_src=al&authuser=0")
#     # other actions...
#     sleep(10)
#     await browser.close()

# async def main():
#     async with async_playwright() as playwright:
#         await run(playwright)
# asyncio.run(main())

# yha synchronouse programing ka example hai.
# from playwright.sync_api import sync_playwright, Playwright
# from time import sleep
# def run(playwright: Playwright):
#     chromium = playwright.chromium # or "firefox" or "webkit".
#     browser = chromium.launch(
#         headless=False
#     )

#     page = browser.new_page()
#     page.goto("https://www.google.com/travel/?dest_src=al&authuser=0")
#     # other actions...
#     sleep(10)
#     browser.close()

# with sync_playwright() as playwright:
#     run(playwright)




# from playwright.sync_api import sync_playwright

# def quick_highlight():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Direct CSS injection for all elements
#         page.evaluate("""
#             // Sab elements pe hover effect
#             const style = document.createElement('style');
#             style.textContent = `
#                 *:hover {
#                     outline: 2px solid red !important;
#                     # background-color: rgba(255, 0, 0, 0.1) !important;
#                 }
#             `;
#             document.head.appendChild(style);
#         """)
        
#         input("Move mouse around to see highlights. Press Enter to exit...")
#         browser.close()

# # Run karo
# quick_highlight()


# from playwright.sync_api import sync_playwright

# class ElementHighlighter:
#     def __init__(self):
#         self.selected_element = None
    
#     def start_highlighting(self):
#         with sync_playwright() as p:
#             browser = p.chromium.launch(headless=False)
#             self.page = browser.new_page()
            
#             # Highlight CSS setup
#             self.setup_highlight_styles()
            
#             self.page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
            
#             # Event listeners setup karo
#             self.setup_event_listeners()
            
#             print("Move mouse to highlight, click to select element")
#             input("Press Enter to exit...")
            
#             browser.close()
    
#     def setup_highlight_styles(self):
#         self.page.add_style_tag(content="""
#             .temp-highlight {
#                 outline: 2px dashed blue !important;
#             }
#             .perm-highlight {
#                 border: 3px solid red !important;
#                 background-color: rgba(255, 0, 0, 0.2) !important;
#             }
#             .info-box {
#                 position: fixed;
#                 top: 10px;
#                 right: 10px;
#                 background: black;
#                 color: white;
#                 padding: 10px;
#                 border-radius: 5px;
#                 z-index: 10000;
#                 font-family: Arial;
#                 font-size: 12px;
#             }
#         """)
    
#     def setup_event_listeners(self):
#         # Mouse move pe temporary highlight
#         self.page.on("mousemove", self.handle_mouse_move)
        
#         # Click pe permanent selection
#         self.page.on("click", self.handle_click)
    
#     def handle_mouse_move(self, event):
#         # Remove previous temporary highlight
#         self.page.evaluate("""
#             const prev = document.querySelector('.temp-highlight');
#             if (prev) prev.classList.remove('temp-highlight');
#         """)
        
#         # Add new temporary highlight
#         self.page.evaluate("""
#             const el = document.elementFromPoint(%s, %s);
#             if (el && !el.classList.contains('perm-highlight')) {
#                 el.classList.add('temp-highlight');
#             }
#         """ % (event.x, event.y))
    
#     def handle_click(self, event):
#         event.preventDefault()
        
#         # Remove previous permanent highlight
#         if self.selected_element:
#             self.page.evaluate("""
#                 document.querySelector('.perm-highlight').classList.remove('perm-highlight');
#             """)
        
#         # Add permanent highlight to clicked element
#         result = self.page.evaluate("""
#             const el = document.elementFromPoint(%s, %s);
#             el.classList.add('perm-highlight');
#             el.classList.remove('temp-highlight');
            
#             return {
#                 tag: el.tagName,
#                 id: el.id || '',
#                 classes: el.className || '',
#                 text: el.textContent?.trim().slice(0, 100) || ''
#             };
#         """ % (event.x, event.y))
        
#         self.selected_element = result
#         print("🔍 Selected Element:")
#         print(f"   Tag: {result['tag']}")
#         print(f"   ID: {result['id']}")
#         print(f"   Classes: {result['classes']}")
#         print(f"   Text: {result['text']}")
        
#         return result

# # Usage
# if __name__ == "__main__":
#     highlighter = ElementHighlighter()
#     highlighter.start_highlighting()


# yha kam nhi kar raha hai

# from playwright.sync_api import sync_playwright

# def select_element_on_click():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
        
#         # Highlight CSS add karo
#         page.add_style_tag(content="""
#             .selected-element {
#                 outline: 4px solid #ff0000 !important;
#                 background-color: rgba(255, 255, 0, 0.3) !important;
#                 box-shadow: 0 0 15px red !important;
#                 cursor: crosshair !important;
#             }
#         """)
        
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         print("Click on any element to select it...")
        
#         def handle_click(event):
#             # Click event rok do
#             event.preventDefault()
            
#             # Pehle selected element ka highlight hatao
#             page.evaluate("""
#                 const prev = document.querySelector('.selected-element');
#                 if (prev) prev.classList.remove('selected-element');
#             """)
            
#             # Naya element highlight karo
#             page.evaluate("""
#                 document.elementFromPoint(%s, %s).classList.add('selected-element');
#             """ % (event.x, event.y))
            
#             # Element ki information get karo
#             element_info = page.evaluate("""
#                 const el = document.elementFromPoint(%s, %s);
#                 return {
#                     tag: el.tagName,
#                     id: el.id,
#                     classes: el.className,
#                     text: el.textContent?.slice(0, 50) || ''
#                 };
#             """ % (event.x, event.y))
            
#             print(f"Selected Element: {element_info}")
        
#         page.on("click", handle_click)
        
#         input("Press Enter to stop selection...")
#         browser.close()

# select_element_on_click()

# from playwright.sync_api import sync_playwright

# def highlight_elements():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
        
#         # CSS inject karo for highlighting
#         page.add_style_tag(content="""
#             .playwright-highlight {
#                 border: 3px solid red !important;
#                 background-color: yellow !important;
#                 box-shadow: 0 0 10px red !important;
#             }
#         """)
        
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Mouse move pe highlight
#         def handle_mouse_move(event):
#             # Pehle wala highlight hatao
#             page.evaluate("""
#                 const prev = document.querySelector('.playwright-highlight');
#                 if (prev) prev.classList.remove('playwright-highlight');
#             """)
            
#             # Naye element ko highlight karo
#             page.evaluate("""
#                 document.elementFromPoint(%s, %s).classList.add('playwright-highlight');
#             """ % (event.x, event.y))
        
#         page.on("mousemove", handle_mouse_move)
        
#         print("Moving mouse around... elements will be highlighted")
#         input("Press Enter to stop highlighting...")
        
#         browser.close()

# highlight_elements()


# from playwright.sync_api import sync_playwright
# import json

# class HoverHighlighter:
#     def __init__(self):
#         self.current_element = None
        
#     def start_hover_highlight(self, url):
#         with sync_playwright() as p:
#             browser = p.chromium.launch(headless=False)
#             page = browser.new_page()
#             page.goto(url)
            
#             self.setup_highlight_styles(page)
#             self.setup_mouse_tracking(page)
            
#             print("🎯 Mouse hover karo kisi bhi element par - wo highlight hoga")
#             print("Press Ctrl+C to stop...")
            
#             try:
#                 # Keep running
#                 while True:
#                     page.wait_for_timeout(1000)
#             except KeyboardInterrupt:
#                 print("\nStopping hover highlight...")
#             finally:
#                 browser.close()
    
#     def setup_highlight_styles(self, page):
#         # Highlight CSS inject karo
#         page.add_style_tag(content="""
#             .python-hover-highlight {
#                 outline: 3px solid #ff0000 !important;
#                 background-color: rgba(255, 0, 0, 0.1) !important;
#                 box-shadow: 0 0 15px rgba(255, 0, 0, 0.5) !important;
#                 transition: all 0.2s ease !important;
#             }
            
#             .hover-info {
#                 position: fixed;
#                 top: 10px;
#                 left: 10px;
#                 background: rgba(0, 0, 0, 0.9);
#                 color: white;
#                 padding: 10px;
#                 border-radius: 5px;
#                 font-family: Arial, sans-serif;
#                 font-size: 12px;
#                 z-index: 10000;
#                 border: 1px solid #fff;
#                 max-width: 300px;
#             }
#         """)
    
#     def setup_mouse_tracking(self, page):
#         def handle_mouse_move(event):
#             x, y = event.x, event.y
            
#             # Python direct CSS execute kar raha hai
#             result = page.evaluate("""
#                 ([x, y]) => {
#                     // Pehle wala highlight hatao
#                     const prevHighlight = document.querySelector('.python-hover-highlight');
#                     if (prevHighlight) {
#                         prevHighlight.classList.remove('python-hover-highlight');
#                     }
                    
#                     // Pehle wala info box hatao
#                     const prevInfo = document.querySelector('.hover-info');
#                     if (prevInfo) {
#                         prevInfo.remove();
#                     }
                    
#                     // Naya element dhundho
#                     const element = document.elementFromPoint(x, y);
#                     if (!element) return null;
                    
#                     // Naya element highlight karo
#                     element.classList.add('python-hover-highlight');
                    
#                     // Info box banayo
#                     const infoBox = document.createElement('div');
#                     infoBox.className = 'hover-info';
#                     infoBox.innerHTML = `
#                         <strong>Tag:</strong> ${element.tagName}<br>
#                         <strong>ID:</strong> ${element.id || 'N/A'}<br>
#                         <strong>Classes:</strong> ${element.className || 'N/A'}<br>
#                         <strong>Text:</strong> ${element.textContent?.trim().slice(0, 30) || 'N/A'}
#                     `;
#                     document.body.appendChild(infoBox);
                    
#                     return {
#                         tag: element.tagName,
#                         id: element.id,
#                         classes: element.className,
#                         text: element.textContent?.trim().slice(0, 50) || ''
#                     };
#                 }
#             """, [x, y])
            
#             if result:
#                 self.current_element = result
#                 # Python side pe bhi print karo
#                 print(f"🖱️  Hovering: {result['tag']} | ID: {result['id']} | Classes: {result['classes']}")
        
#         page.on("mousemove", handle_mouse_move)

# # Usage
# if __name__ == "__main__":
#     highlighter = HoverHighlighter()
#     highlighter.start_hover_highlight("https://www.google.com/travel/?dest_src=al&authuser=0")



# from playwright.sync_api import sync_playwright

# class HoverLogic:
#     def __init__(self):
#         self.last_element = None
    
#     def start_hover(self, url):
#         with sync_playwright() as p:
#             browser = p.chromium.launch(headless=False)
#             page = browser.new_page()
#             page.goto(url)
            
#             # CSS setup
#             page.add_style_tag(content="""
#                 .smart-highlight {
#                     outline: 3px solid #ff0000 !important;
#                     background: rgba(255, 255, 0, 0.3) !important;
#                 }
#             """)
            
#             # Optimized mouse handler
#             def smart_mouse_handler(event):
#                 current_element = self.get_element_at_point(page, event.x, event.y)
                
#                 if current_element != self.last_element:
#                     # Only update if element changed (performance)
#                     self.remove_highlight(page, self.last_element)
#                     self.apply_highlight(page, current_element)
#                     self.last_element = current_element
            
#             page.on("mousemove", smart_mouse_handler)
            
#             print("Smart hover active - elements highlight on hover!")
#             input("Press Enter to exit...")
#             browser.close()
    
#     def get_element_at_point(self, page, x, y):
#         """Get element at specific coordinates"""
#         return page.evaluate("""
#             ([x, y]) => {
#                 return document.elementFromPoint(x, y);
#             }
#         """, [x, y])
    
#     def remove_highlight(self, page, element):
#         """Remove highlight from element"""
#         if element:
#             page.evaluate("""
#                 (element) => {
#                     element.classList.remove('smart-highlight');
#                 }
#             """, element)
    
#     def apply_highlight(self, page, element):
#         """Apply highlight to element"""
#         if element:
#             page.evaluate("""
#                 (element) => {
#                     element.classList.add('smart-highlight');
#                 }
#             """, element)

# # Usage
# logic = HoverLogic()
# logic.start_hover("https://www.google.com/travel/?dest_src=al&authuser=0")



# from playwright.sync_api import sync_playwright

# def simple_hover_logic():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Single function me pure logic
#         def hover_logic(event):
#             page.evaluate("""
#                 (function(x, y) {
#                     // 1. Remove old highlight
#                     const old = document.querySelector('.h-highlight');
#                     if (old) old.classList.remove('h-highlight');
                    
#                     // 2. Find new element
#                     const newEl = document.elementFromPoint(x, y);
#                     if (newEl) {
#                         // 3. Apply new highlight
#                         newEl.classList.add('h-highlight');
#                     }
#                 })(%d, %d)
#             """ % (event.x, event.y))
        
#         # Style inject
#         page.add_style_tag(content=".h-highlight { border: 2px solid red !important; }")
        
#         # Event attach
#         page.on("mousemove", hover_logic)
        
#         input("Hover logic running... Press Enter to stop")
#         browser.close()

# # Run
# simple_hover_logic()


# from playwright.sync_api import sync_playwright

# def working_hover_logic():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
        
#         # Console messages capture karo
#         page.on("console", lambda msg: print(f"Browser: {msg.text}"))
        
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Wait for page to load completely
#         page.wait_for_load_state('networkidle')
        
#         # Highlight CSS inject karo
#         page.evaluate("""
#             const style = document.createElement('style');
#             style.textContent = `
#                 .h-highlight {
#                     border: 3px solid red !important;
#                     background-color: yellow !important;
#                     box-shadow: 0 0 10px red !important;
#                 }
#             `;
#             document.head.appendChild(style);
#             console.log('Highlight styles added');
#         """)
        
#         # Hover logic function
#         def handle_hover(event):
#             # Use evaluate with explicit function and parameters
#             page.evaluate("""
#                 function highlightAtPoint(x, y) {
#                     // Remove previous highlight
#                     const previous = document.querySelector('.h-highlight');
#                     if (previous) {
#                         previous.classList.remove('h-highlight');
#                     }
                    
#                     // Highlight new element
#                     const element = document.elementFromPoint(x, y);
#                     if (element) {
#                         element.classList.add('h-highlight');
#                         return element.tagName;
#                     }
#                     return null;
#                 }
#             """ + f"highlightAtPoint({event.x}, {event.y})")
        
#         # Attach event listener
#         page.on("mousemove", handle_hover)
        
#         print("✅ Hover logic working! Move mouse on the page...")
#         input("Press Enter to stop...")
        
#         browser.close()

# # Run this version
# working_hover_logic()



# from playwright.sync_api import sync_playwright

# def simple_hover_logic():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Pehle check karo page load hua ya nahi
#         print("Page loaded:", page.title())
        
#         # Style inject karo - yeh pehle karo
#         page.add_style_tag(content="""
#             .h-highlight {
#                 border: 3px solid red !important;
#                 background-color: yellow !important;
#                 box-shadow: 0 0 10px red !important;
#             }
#         """)
#         print("CSS injected successfully")
        
#         # Single function me pure logic - CORRECTED VERSION
#         def hover_logic(event):
#             try:
#                 # Method 1: Direct evaluate with parameters
#                 page.evaluate("""
#                     function(x, y) {
#                         console.log('Mouse at:', x, y);
#                         // 1. Remove old highlight
#                         const old = document.querySelector('.h-highlight');
#                         if (old) {
#                             old.classList.remove('h-highlight');
#                             console.log('Removed highlight from:', old.tagName);
#                         }
                        
#                         // 2. Find new element
#                         const newEl = document.elementFromPoint(x, y);
#                         if (newEl) {
#                             // 3. Apply new highlight
#                             newEl.classList.add('h-highlight');
#                             console.log('Added highlight to:', newEl.tagName);
#                         } else {
#                             console.log('No element found at:', x, y);
#                         }
#                     }
#                 """, event.x, event.y)
                
#             except Exception as e:
#                 print(f"Error in hover logic: {e}")
        
#         # Event attach karo
#         page.on("mousemove", hover_logic)
        
#         # Console messages capture karo for debugging
#         def on_console(msg):
#             print(f"Browser Console: {msg.text}")
        
#         page.on("console", on_console)
        
#         print("Hover logic running... Move your mouse on the page!")
#         print("Press Enter to stop...")
#         input()
        
#         browser.close()

# # Run
# simple_hover_logic()


# from playwright.sync_api import sync_playwright

# def hover_highlight_pure_python():
#     with sync_playwright() as p:
#         # Browser launch karo
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
        
#         # Website open karo
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
#         print("✅ Website loaded successfully")
        
#         # STEP 1: CSS inject karo for highlighting
#         page.add_style_tag(content="""
#             .python-hover-highlight {
#                 border: 3px solid red !important;
#                 background-color: yellow !important;
#                 box-shadow: 0 0 10px red !important;
#             }
#         """)
#         print("✅ CSS injected for highlighting")
        
#         # STEP 2: Mouse move event handle karo
#         def handle_mouse_move(event):
#             x, y = event.x, event.y
            
#             # Pure Python code - JavaScript execute kar raha hai
#             page.evaluate("""
#                 function highlightElement(x, y) {
#                     // Pehle wala highlight hatao
#                     const previous = document.querySelector('.python-hover-highlight');
#                     if (previous) {
#                         previous.classList.remove('python-hover-highlight');
#                     }
                    
#                     // Naya element find karo
#                     const element = document.elementFromPoint(x, y);
#                     if (element) {
#                         // Naya element highlight karo
#                         element.classList.add('python-hover-highlight');
#                         return true;
#                     }
#                     return false;
#                 }
#             """ + f"highlightElement({x}, {y})")
        
#         # STEP 3: Event listener attach karo
#         page.on("mousemove", handle_mouse_move)
        
#         print("🎯 **Ab browser me kisi bhi element par hover karo - wo RED highlight hoga!**")
#         print("🖱️  Mouse move karo different elements par")
#         input("⏹️  Stop karne ke liye Enter press karo...")
        
#         browser.close()
#         print("✅ Browser closed")

# # Run karo
# hover_highlight_pure_python()



# from playwright.sync_api import sync_playwright

# def simple_hover_highlight():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # CSS directly inject karo
#         page.evaluate("""
#             // Highlight style
#             const style = document.createElement('style');
#             style.textContent = `
#                 .hover-highlight {
#                     outline: 3px solid red !important;
#                     background: rgba(255, 0, 0, 0.2) !important;
#                 }
#             `;
#             document.head.appendChild(style);
#         """)
        
#         # Mouse move handler
#         def on_mouse_move(event):
#             # Direct JavaScript execute karo
#             page.evaluate(f"""
#                 const prev = document.querySelector('.hover-highlight');
#                 if (prev) prev.classList.remove('hover-highlight');
                
#                 const el = document.elementFromPoint({event.x}, {event.y});
#                 if (el) el.classList.add('hover-highlight');
#             """)
        
#         page.on("mousemove", on_mouse_move)
        
#         print("🚀 Hover highlight ACTIVATED!")
#         print("Move mouse on elements in browser...")
#         input("Press Enter to exit...")
        
#         browser.close()

# # Run karo
# simple_hover_highlight()


# from playwright.sync_api import sync_playwright

# def advanced_hover_highlight():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://www.google.com/travel/?dest_src=al&authuser=0')
        
#         # Better looking CSS
#         page.add_style_tag(content="""
#             .advanced-highlight {
#                 border: 3px solid #ff0000 !important;
#                 background-color: rgba(255, 255, 0, 0.3) !important;
#                 box-shadow: 0 0 15px rgba(255, 0, 0, 0.5) !important;
#                 transition: all 0.2s ease !important;
#             }
#         """)
        
#         last_element = None
        
#         def handle_hover(event):
#             nonlocal last_element
            
#             result = page.evaluate("""
#                 function(x, y) {
#                     // Remove previous highlight
#                     const prev = document.querySelector('.advanced-highlight');
#                     if (prev) prev.classList.remove('advanced-highlight');
                    
#                     // Highlight new element
#                     const current = document.elementFromPoint(x, y);
#                     if (current) {
#                         current.classList.add('advanced-highlight');
#                         return current.tagName;
#                     }
#                     return null;
#                 }
#             """, event.x, event.y)
            
#             if result and result != last_element:
#                 print(f"🔍 Highlighted: <{result}> element")
#                 last_element = result
        
#         page.on("mousemove", handle_hover)
        
#         print("✨ ADVANCED HOVER HIGHLIGHT ACTIVATED!")
#         print("📝 Elements will be highlighted as you hover over them")
#         print("⏹️  Press Enter to stop...")
        
#         input()
#         browser.close()

# # Run karo
# advanced_hover_highlight()


# from playwright.sync_api import sync_playwright
# import time

# def test_hover_highlight():
#     with sync_playwright() as p:
#         # Browser launch with visible window
#         browser = p.chromium.launch(
#             headless=False,
#             args=['--window-size=1200,800']
#         )
#         page = browser.new_page()
        
#         # Set viewport size
#         page.set_viewport_size({"width": 1200, "height": 800})
        
#         # Go to website
#         page.goto('https://google.com')
#         print("Page loaded")
#         time.sleep(2)
        
#         # Method 1: Direct JavaScript execution for hover
#         page.evaluate("""
#             // Add hover styles
#             const style = document.createElement('style');
#             style.innerHTML = `
#                 .hover-highlight {
#                     border: 3px solid red !important;
#                     background: yellow !important;
#                 }
#             `;
#             document.head.appendChild(style);
            
#             // Add mouse move listener
#             document.addEventListener('mousemove', function(e) {
#                 // Remove previous highlight
#                 const prev = document.querySelector('.hover-highlight');
#                 if (prev) prev.classList.remove('hover-highlight');
                
#                 // Add highlight to current element
#                 if (e.target) {
#                     e.target.classList.add('hover-highlight');
#                 }
#             });
#         """)
        
#         print("Hover highlighting activated! Move your mouse on the page.")
#         input("Press Enter to close...")
#         browser.close()

# # Run this
# test_hover_highlight()



# from playwright.sync_api import sync_playwright

# def working_hover():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://google.com')
        
#         # STEP 1: CSS DEFINE karo (static)
#         page.add_style_tag(content="""
#             .highlight-on-hover {
#                 border: 3px solid red !important;
#                 background-color: yellow !important;
#             }
#         """)
        
#         # STEP 2: JavaScript EXECUTE karo (dynamic)
#         def handle_mouse_move(event):
#             page.evaluate("""
#                 function(x, y) {
#                     // Pehle class hatao
#                     const prev = document.querySelector('.highlight-on-hover');
#                     if (prev) prev.classList.remove('highlight-on-hover');
                    
#                     // Naye element ko class add karo
#                     const newEl = document.elementFromPoint(x, y);
#                     if (newEl) newEl.classList.add('highlight-on-hover');
#                 }
#             """, event.x, event.y)
        
#         page.on("mousemove", handle_mouse_move)
        
#         input("Hover working... Press Enter")
#         browser.close()

# working_hover()




# from playwright.sync_api import sync_playwright
# import json
# import os
# from datetime import datetime

# def element_html_css_extractor():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://google.com')
        
#         print("🚀 Element HTML-CSS Extractor Started!")
#         print("🎯 Hover over elements to highlight, CLICK to extract HTML+CSS")
        
#         # CSS for highlighting
#         page.add_style_tag(content="""
#             .selected-element {
#                 border: 3px solid red !important;
#                 background: rgba(255, 0, 0, 0.2) !important;
#                 cursor: crosshair !important;
#             }
#             .hover-element {
#                 border: 2px dashed blue !important;
#                 background: rgba(0, 0, 255, 0.1) !important;
#             }
#         """)
        
#         selected_element_data = None
        
#         # Hover functionality
#         def handle_mouse_move(event):
#             page.evaluate("""
#                 function(x, y) {
#                     const prev = document.querySelector('.hover-element');
#                     if (prev) prev.classList.remove('hover-element');
                    
#                     const element = document.elementFromPoint(x, y);
#                     if (element && !element.classList.contains('selected-element')) {
#                         element.classList.add('hover-element');
#                     }
#                 }
#             """, event.x, event.y)
        
#         # Click functionality - HTML + CSS Extract
#         def handle_click(event):
#             nonlocal selected_element_data
            
#             # Remove previous selection
#             page.evaluate("document.querySelectorAll('.selected-element').forEach(el => el.classList.remove('selected-element'));")
            
#             # Get element data
#             element_data = page.evaluate("""
#                 function(x, y) {
#                     const element = document.elementFromPoint(x, y);
#                     if (!element) return null;
                    
#                     // Select the element
#                     element.classList.add('selected-element');
                    
#                     // Get HTML
#                     const html = element.outerHTML;
                    
#                     // Get computed CSS
#                     const computedStyles = window.getComputedStyle(element);
#                     const cssProps = {};
#                     for (let i = 0; i < computedStyles.length; i++) {
#                         const prop = computedStyles[i];
#                         cssProps[prop] = computedStyles.getPropertyValue(prop);
#                     }
                    
#                     // Get inline CSS
#                     const inlineStyles = element.style;
#                     const inlineCss = {};
#                     for (let i = 0; i < inlineStyles.length; i++) {
#                         const prop = inlineStyles[i];
#                         inlineCss[prop] = inlineStyles.getPropertyValue(prop);
#                     }
                    
#                     return {
#                         tag: element.tagName,
#                         id: element.id || '',
#                         classes: element.className || '',
#                         html: html,
#                         computed_css: cssProps,
#                         inline_css: inlineCss,
#                         text: element.textContent?.trim().slice(0, 100) || ''
#                     };
#                 }
#             """, event.x, event.y)
            
#             if element_data:
#                 selected_element_data = element_data
#                 print(f"\n✅ ELEMENT SELECTED!")
#                 print(f"   Tag: {element_data['tag']}")
#                 print(f"   ID: {element_data['id']}")
#                 print(f"   Classes: {element_data['classes']}")
#                 print(f"   Text: {element_data['text']}")
                
#                 # Ask user if they want to download
#                 download_choice = input("\n📥 Download HTML & CSS? (y/n): ").lower()
#                 if download_choice == 'y':
#                     download_element_data(element_data)
        
#         # Download function
#         def download_element_data(element_data):
#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#             filename = f"element_{element_data['tag']}_{timestamp}"
            
#             # Create downloads directory
#             os.makedirs("downloads", exist_ok=True)
            
#             # Save HTML
#             html_file = f"downloads/{filename}.html"
#             with open(html_file, 'w', encoding='utf-8') as f:
#                 f.write("<!-- Extracted Element HTML -->\n")
#                 f.write("<!DOCTYPE html>\n<html>\n<head>\n")
#                 f.write("<meta charset='UTF-8'>\n")
#                 f.write("<title>Extracted Element</title>\n")
#                 f.write("<style>\n")
#                 f.write("body { padding: 20px; font-family: Arial; }\n")
#                 f.write(".extracted-element { margin: 20px 0; padding: 10px; border: 1px solid #ccc; }\n")
#                 f.write("</style>\n</head>\n<body>\n")
#                 f.write(f"<h1>Extracted {element_data['tag']} Element</h1>\n")
#                 f.write(f"<div class='extracted-element'>\n")
#                 f.write(element_data['html'])
#                 f.write("\n</div>\n</body>\n</html>")
            
#             # Save CSS
#             css_file = f"downloads/{filename}_styles.json"
#             with open(css_file, 'w', encoding='utf-8') as f:
#                 json.dump({
#                     'computed_styles': element_data['computed_css'],
#                     'inline_styles': element_data['inline_css'],
#                     'element_info': {
#                         'tag': element_data['tag'],
#                         'id': element_data['id'],
#                         'classes': element_data['classes']
#                     }
#                 }, f, indent=2, ensure_ascii=False)
            
#             # Save clean CSS (only non-default values)
#             clean_css_file = f"downloads/{filename}_clean.css"
#             with open(clean_css_file, 'w', encoding='utf-8') as f:
#                 f.write(f"/* CSS for {element_data['tag']} element */\n")
#                 f.write(f"#{element_data['id']} " if element_data['id'] else "")
#                 f.write(f".{element_data['classes'].replace(' ', '.')} " if element_data['classes'] else "")
#                 f.write("{\n")
                
#                 # Filter out default values and add meaningful CSS
#                 for prop, value in element_data['computed_css'].items():
#                     if value and value not in ['0px', 'none', 'auto', 'normal', 'rgba(0, 0, 0, 0)']:
#                         if not prop.startswith('-webkit') and not prop.startswith('margin-') and not prop.startswith('padding-'):
#                             f.write(f"    {prop}: {value};\n")
#                 f.write("}\n")
            
#             print(f"📁 Files saved:")
#             print(f"   📄 HTML: {html_file}")
#             print(f"   🎨 CSS (JSON): {css_file}")
#             print(f"   ✨ Clean CSS: {clean_css_file}")
        
#         # Event listeners
#         page.on("mousemove", handle_mouse_move)
#         page.on("click", handle_click)
        
#         print("\n🖱️  INSTRUCTIONS:")
#         print("1. Hover over elements to see blue highlight")
#         print("2. CLICK on any element to select it (red highlight)")
#         print("3. Type 'y' to download HTML + CSS")
#         print("4. Type 'n' to continue selecting other elements")
#         print("5. Press Ctrl+C to exit")
        
#         try:
#             while True:
#                 page.wait_for_timeout(1000)
#         except KeyboardInterrupt:
#             print("\n👋 Exiting...")
#         finally:
#             browser.close()

# # Run the extractor
# element_html_css_extractor()





# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup
# import cssutils

# def simple_extractor():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         page = browser.new_page()
#         page.goto('https://google.com')
        
#         # Element select karo
#         element_html = page.evaluate("""
#             () => {
#                 const element = document.querySelector('h1');
#                 return element.outerHTML;
#             }
#         """)
        
#         # HTML parse karo (Beautiful Soup)
#         soup = BeautifulSoup(element_html, 'html.parser')
#         print(f"Tag: {soup.find().name}")
#         print(f"Text: {soup.find().text}")
        
#         # CSS parse karo (cssutils)
#         css = "h1 { color: red; font-size: 24px; }"
#         sheet = cssutils.parseString(css)
#         for rule in sheet:
#             print(f"CSS Rule: {rule.selectorText}")
        
#         browser.close()

# simple_extractor()




# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup
# import cssutils

# def extract_dynamic_content(url):
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=True)
#         page = browser.new_page()
#         page.goto(url)
        
#         # JavaScript execute hone do
#         page.wait_for_timeout(3000)
        
#         # 1. HTML Extract (After JavaScript execution)
#         html_content = page.content()
#         soup = BeautifulSoup(html_content, 'html.parser')
        
#         # 2. CSS Extract - All stylesheets
#         css_content = page.evaluate("""
#             () => {
#                 let allCSS = '';
#                 for (let sheet of document.styleSheets) {
#                     try {
#                         for (let rule of sheet.cssRules) {
#                             allCSS += rule.cssText + '\\n';
#                         }
#                     } catch(e) {
#                         // Cross-origin stylesheets
#                     }
#                 }
#                 return allCSS;
#             }
#         """)
        
#         # 3. Parse CSS with cssutils
#         if css_content:
#             sheet = cssutils.parseString(css_content)
#             print(f"🎨 CSS Rules Found: {len(sheet.cssRules)}")
        
#         browser.close()
        
#         return {
#             'html': soup.prettify(),
#             'css': css_content,
#             'dynamic_elements': len(soup.find_all('[data-js]'))
#         }

# # Dynamic content bhi extract ho jayega
# result = extract_dynamic_content('https://www.google.com')

# print(result)



# import asyncio
# from playwright.async_api import async_playwright, Playwright
# import json
# import os
# from datetime import datetime

# class MyExtractor():
#     def __init__(self):
#         self.selected_element = None
        
#     async def run_browser(self, playwright: Playwright):
#         chromium = playwright.chromium
#         self.browser = await chromium.launch(headless=False)
#         self.page = await self.browser.new_page()
#         await self.page.goto("https://www.google.com/travel/?dest_src=al&authuser=0")
        
#     async def highlight_element(self):
#         await self.page.evaluate("""
#             // Add hover style
#             const style = document.createElement('style');
#             style.textContent = `
#                 .hover-highlight {
#                     border: 3px solid red !important;
#                     background-color: yellow !important;
#                     cursor: crosshair !important;
#                 }
#                 .selected-element {
#                     border: 3px solid blue !important;
#                     background-color: lightblue !important;
#                     box-shadow: 0 0 10px blue !important;
#                 }
#             `;
#             document.head.appendChild(style);
            
#             // Add mouse move listener for hover
#             document.addEventListener('mousemove', function(e) {
#                 // Remove previous hover highlight
#                 const prev = document.querySelector('.hover-highlight');
#                 if (prev && !prev.classList.contains('selected-element')) {
#                     prev.classList.remove('hover-highlight');
#                 }
                
#                 // Add hover highlight to current element
#                 if (e.target && !e.target.classList.contains('selected-element')) {
#                     e.target.classList.add('hover-highlight');
#                 }
#             });
            
#             // Add click listener for selection
#             let selectedElement = null;
#             document.addEventListener('click', function(e) {
#                 e.preventDefault();
#                 e.stopPropagation();
                
#                 // Remove previous selection
#                 if (selectedElement) {
#                     selectedElement.classList.remove('selected-element');
#                 }
                
#                 // Add selection to clicked element
#                 selectedElement = e.target;
#                 selectedElement.classList.add('selected-element');
#                 selectedElement.classList.remove('hover-highlight');
                
#                 // Get element data
#                 const elementData = {
#                     tag: selectedElement.tagName,
#                     id: selectedElement.id || '',
#                     classes: selectedElement.className || '',
#                     html: selectedElement.outerHTML,
#                     text: selectedElement.textContent?.trim().slice(0, 100) || ''
#                 };
                
#                 // Send to Python
#                 window.elementSelected(elementData);
#             });
#         """)
        
#     async def Extract_html_css(self):
#         # Expose function to receive element data from JavaScript
#         await self.page.expose_function("elementSelected", self.handle_element_selection)
        
#         print("Hover over elements to see RED highlight")
#         print("CLICK on any element to select it (BLUE highlight)")
#         print("HTML and CSS will be automatically saved!")
        
#         # Wait for user to select elements
#         try:
#             while True:
#                 await asyncio.sleep(1)
#                 if self.selected_element:
#                     # Reset for next selection
#                     self.selected_element = None
#         except KeyboardInterrupt:
#             print("\n👋 Exiting...")
        
#     async def handle_element_selection(self, element_data):
#         """JavaScript se element data receive karta hai"""
#         print(f"\n ELEMENT SELECTED!")
#         print(f"   Tag: {element_data['tag']}")
#         print(f"   ID: {element_data['id']}")
#         print(f"   Classes: {element_data['classes']}")
#         print(f"   Text: {element_data['text'][:50]}...")
        
#         # Extract CSS for this element
#         css_data = await self.extract_element_css(element_data)
        
#         # Save to files
#         await self.save_to_files(element_data, css_data)
        
#         self.selected_element = element_data
    
#     async def extract_element_css(self, element_data):
#         """Element ki CSS extract karta hai"""
#         css_data = await self.page.evaluate("""
#             function(elementInfo) {
#                 const element = document.querySelector('.selected-element');
#                 if (!element) return null;
                
#                 // Get computed styles
#                 const computedStyles = window.getComputedStyle(element);
#                 const computedCSS = {};
#                 for (let i = 0; i < computedStyles.length; i++) {
#                     const prop = computedStyles[i];
#                     computedCSS[prop] = computedStyles.getPropertyValue(prop);
#                 }
                
#                 // Get inline styles
#                 const inlineStyles = element.style;
#                 const inlineCSS = {};
#                 for (let i = 0; i < inlineStyles.length; i++) {
#                     const prop = inlineStyles[i];
#                     inlineCSS[prop] = inlineStyles.getPropertyValue(prop);
#                 }
                
#                 return {
#                     computed: computedCSS,
#                     inline: inlineCSS
#                 };
#             }
#         """, element_data)
        
#         return css_data
#     # async def extract_element_css(self, element_data):
#     #     """Element ki CSS extract karta hai - IMPROVED"""
#     #     css_data = await self.page.evaluate("""
#     #         function(clickedElementInfo) {
#     #             // DIRECTLY clicked element use karo (event target)
#     #             const element = document.elementFromPoint(clickedElementInfo.x, clickedElementInfo.y);
#     #             if (!element) return null;
                
#     #             // Get computed styles
#     #             const computedStyles = window.getComputedStyle(element);
#     #             const computedCSS = {};
#     #             for (let i = 0; i < computedStyles.length; i++) {
#     #                 const prop = computedStyles[i];
#     #                 computedCSS[prop] = computedStyles.getPropertyValue(prop);
#     #             }
                
#     #             // Get inline styles
#     #             const inlineStyles = element.style;
#     #             const inlineCSS = {};
#     #             for (let i = 0; i < inlineStyles.length; i++) {
#     #                 const prop = inlineStyles[i];
#     #                 inlineCSS[prop] = inlineStyles.getPropertyValue(prop);
#     #             }
                
#     #             return {
#     #                 computed: computedCSS,
#     #                 inline: inlineCSS,
#     #                 element_found: element.tagName  // Confirmation ke liye
#     #             };
#     #         }
#         # """, {
#         #     'x': element_data.get('click_x', 0),  # Click coordinates
#         #     'y': element_data.get('click_y', 0)
#         # })
        
#     #     return css_data
        
#     async def save_to_files(self, element_data, css_data):
#         """HTML aur CSS files me save karta hai"""
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         element_name = f"{element_data['tag']}_{element_data['id'] or 'element'}"
#         filename = f"{element_name}_{timestamp}"
        
#         # Create downloads directory
#         os.makedirs("downloads", exist_ok=True)
        
#         # Save HTML file
#         html_file = f"downloads/{filename}.html"
#         with open(html_file, 'w', encoding='utf-8') as f:
#             f.write("<!DOCTYPE html>\n")
#             f.write("<html>\n<head>\n")
#             f.write("<meta charset='UTF-8'>\n")
#             f.write(f"<title>Extracted {element_data['tag']} Element</title>\n")
#             f.write("<style>\n")
#             f.write("body { font-family: Arial; padding: 20px; }\n")
#             f.write(".extracted-element { border: 1px solid #ccc; padding: 20px; margin: 10px 0; }\n")
#             f.write("</style>\n</head>\n<body>\n")
#             f.write(f"<h1>Extracted {element_data['tag']} Element</h1>\n")
#             f.write("<div class='extracted-element'>\n")
#             f.write(element_data['html'])
#             f.write("\n</div>\n")
#             f.write("</body>\n</html>")
        
#         # Save CSS data as JSON
#         css_json_file = f"downloads/{filename}_css.json"
#         with open(css_json_file, 'w', encoding='utf-8') as f:
#             json.dump({
#                 'element_info': element_data,
#                 'computed_styles': css_data['computed'],
#                 'inline_styles': css_data['inline']
#             }, f, indent=2, ensure_ascii=False)
        
#         # Save clean CSS file
#         css_file = f"downloads/{filename}.css"
#         with open(css_file, 'w', encoding='utf-8') as f:
#             f.write(f"/* CSS for {element_data['tag']} element */\n")
            
#             # Generate CSS selector
#             selector_parts = []
#             if element_data['id']:
#                 selector_parts.append(f"#{element_data['id']}")
#             if element_data['classes']:
#                 for cls in element_data['classes'].split():
#                     selector_parts.append(f".{cls}")
#             if not selector_parts:
#                 selector_parts.append(element_data['tag'].lower())
            
#             selector = "".join(selector_parts)
#             f.write(f"{selector} {{\n")
            
#             # Add meaningful CSS properties
#             meaningful_props = 0
#             for prop, value in css_data['computed'].items():
#                 if value and value not in ['0px', 'none', 'auto', 'normal', 'rgba(0, 0, 0, 0)']:
#                     if not prop.startswith('-webkit') and not prop.startswith('margin-') and not prop.startswith('padding-'):
#                         f.write(f"    {prop}: {value};\n")
#                         meaningful_props += 1
            
#             f.write("}\n")
        
#         print(f"📁 FILES SAVED:")
#         print(f"   📄 HTML: {html_file}")
#         print(f"   🎨 CSS (JSON): {css_json_file}")
#         print(f"   ✨ Clean CSS: {css_file} ({meaningful_props} properties)")
#         print(f"\n🖱️  Select another element or press Ctrl+C to exit")
    
#     async def main(self):
#         async with async_playwright() as playwright:
#             await self.run_browser(playwright)
#             await self.highlight_element()
#             await self.Extract_html_css()
#             await self.browser.close()

# # Run the extractor
# obj = MyExtractor()
# asyncio.run(obj.main())




# from datetime import datetime

# time = datetime.now().strftime("%Y%m%d_%H%M%S")
# print(time)



from bs4 import BeautifulSoup

with open("downloads/extracted_DIV_element_20251026_103538.html", 'r') as file:
    soup = BeautifulSoup(file, 'html.parser')
    # print(soup.prettify())
    # print(type(soup))
    div = soup.find_all("div")

    classes_dict = {}

    for element in soup.find_all(True):
        if element.has_attr('class') and element.get('class'):
            element_info = {
                'Tag': element.name,
                'classes': element.get('class', []),
                'id': element.get('id', '')
            }
            classes_dict[f'{element.name}{id(element)}'] = element_info
            # print(classes_dict)


    # print(classes_dict)
    # print(classes_dict["classes"])
    # print(type(classes_dict))

    classes_list = []

    for e in classes_dict.keys():
        # print(classes_dict[e])
        for a in classes_dict[e]['classes'][0:]:
            # print(a)
            cls = f'.{a}' 
            classes_list.append(cls)


# # print(classes_list)
# for cls in classes_list:
#     print(cls)
            
         
for cls in classes_list:
    print(cls)

print(len(classes_list))

import cssutils
import logging

cssutils.log.setLevel(logging.CRITICAL)

print('file opening....')
with open('temp.css', 'r') as file:
    print('File opened.')
    file_content = file.read() 
    # print(file_content)
sheet = cssutils.parseString(file_content)
    # print(sheet.selectorText)

print('file close....')

try:
    rules = ""
    classes_match = 0
    for rule in sheet:
        if hasattr(rule, 'selectorText'):
            # print(f"selector:{rule.selectorText}")
            selector = rule.selectorText
            # print(selector)
            style = rule.style
                # print(f"This is property{property.name}")

            for cls in classes_list:
                # print('class mil gayi..')
                
                if cls in selector:
                    print(f'class match: {cls}')
                    classes_match += 1
                    for property in style:
                        style_dict = {}
                        # style = str(style_dict)
                        # f"{cls} {{\n    {property.name}: {property.value};\n}}"
                        style = f"\n {cls} {{\n {property.name}:{property.value};\n}}"
                        
                        style_dict[property.name] = property.value
                        print(style_dict)
                        rules += style
                     
                else:
                    continue
        else:
            print('this is @font-face')

    with open('element.css', 'a') as file:
        print('elelment.css file open')
        file.write(rules)
    print(f'Total {classes_match} match')           
    # for rule in rules:
   

    # print('This is last line ')
except Exception as e:
    print(f'An error occured {e}')