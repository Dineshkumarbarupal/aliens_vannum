import asyncio
from playwright.async_api import async_playwright,Playwright  # 
from time import sleep
from datetime import datetime
import os
from bs4 import BeautifulSoup
import cssutils
import logging

#  Warnings ko suppress karne ke liye logging ka use.
cssutils.log.setLevel(logging.CRITICAL)

class MyExtractor():
    def __init__(self):
        # self.page = None
        self.selected_element = None
        
    async def run_browser(self,playwright:Playwright):  # run_browser function playwright object le raha hai.
        chromium = playwright.chromium  # Chromium browser engin select kiya.
        self.browser = await chromium.launch(      # Browser ko start kiya.
            headless=False
        )
        self.page = await self.browser.new_page()     # Browser me naya page ya tab kholta hai.
        await self.page.goto("https://www.google.com/travel/?dest_src=al&authuser=0") # yha website open karta hai.
    async def highlight_element(self):
        await self.page.evaluate("""
            // Add hover style
            const style = document.createElement('style');  // yha line document me style element create karti hai.

            // style element ko css add ki hai                       
            style.textContent = `
                .hover-highlight {
                    border: 3px solid red !important;
                    background-color: yellow !important;
                }
                .selected-element {
                    border: 3px solid blue !important;
                    background-color: lightblue !important;
                }
            `;
            document.head.appendChild(style);  // is code se head me style element ko append kiya hai.
            
            // Add mouse move listener
            document.addEventListener('mousemove', function(e) {
                // Remove previous highlighter
                const prev = document.querySelector('.hover-highlight');
                if (prev) prev.classList.remove('hover-highlight');

                // Add highlight class to current element
                if (e.target) {
                    e.target.classList.add('hover-highlight');
                }
            });
                                 
            // Add click listener for selection
            let selectedElement = null;
            document.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();

                // Select kiye huye element ki click details ko var me stor karta hai.                 
                let selectedElement = e.target;           
                                 
                // Select kiye huye Element ke  data ko nikalata hai.
                const elementData = {
                    tag: selectedElement.tagName,
                    classes: selectedElement.className,
                    id: selectedElement.id ||'',   
                    html: selectedElement.outerHTML,
                    text: selectedElement.textContent?.trim().slice(0,100) || ''                    
                    };   

                // Window object ki madad se python ko element ke data ko send kar raha hu.
                window.elementSelected(elementData)
            });      
        """)
                            
            
    async def Extract_html_css(self):
        #  Expose function ek bridge ki taraha kam karta hai js or python ke bich me.
        await self.page.expose_function('elementSelected', self.Handle_element_selection)

        try:
            while True:
                await asyncio.sleep(1)
                if self.selected_element:
                    self.selected_element = None
        except KeyboardInterrupt:
            print('\n Exiting...')

    async def Handle_element_selection(self, element_data):

        print('\n Element Selected..')
        print(f'Tag: {element_data['tag']}.')
        print(f'Classes: {element_data['classes']}')
        print(f'Id: {element_data['id']}')
        print(f'Text: {element_data['text']}')
        # print(f'Html: {element_data['html']}')
        
        # css = await self.process_html_css(element_data)
        await self.save_element_with_original_styles(element_data)

        self.selected_element = element_data

    async def Extract_element_css(self, element_data):
        # Yha element ki css extract karta hai
        css_data = await self.page.evaluate("""
            function() {
                const element = document.querySelector('.hover-highlight');
                if (!element) return null;
                
                // Get computed styles
                const computedStyles = window.getComputedStyle(element);
                const computedCSS = {};
                                            
                for (let i = 0; i < computedStyles.length; i++){
                    const prop = computedStyles[i];
                    computedCSS[prop] = computedStyles.getPropertyValue(prop);
                }
                
                // Get inline CSS 
                
                const inlineStyle = element.style;
                const inlineCss = {};
                
                for (let i = 0; i < inlineStyle.length; i++){
                    const prop = inlineStyle[i];
                    inlineCss[prop] = inlineStyle.getPropertyValue(prop);
                }
                
                return {
                    computed: computedCSS,
                    inline: inlineCss
                    };
            }
        """)
        # print(css_data)
        return css_data


    async def extract_all_page_css(self):
        all_css = []
        
        try:
            internal_styles = await self.page.evaluate("""() => {
                const styles = [];
                document.querySelectorAll('style').forEach(style => {
                    if (style.textContent) {
                        styles.push(style.textContent);
                    }
                });
                return styles;
            }""")
            
            all_css.extend(internal_styles)

            combined_css = ''.join(all_css)
            
            # cssutils ki vajah se 5-10 second extra lag rahe hai.
            parsed_css = cssutils.parseString(combined_css)
            pretty_css = parsed_css.cssText.decode("utf-8")
            
        except Exception as e:
            print(f"⚠️ Page CSS extraction warning: {e}")
            
        return pretty_css

    async def process_html_css(self, element_data):
        
        all_page_css = await self.extract_all_page_css()
        css = "".join([css for css in all_page_css])
        html = element_data["html"]

        soup = BeautifulSoup(html, 'html.parser')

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

        classes_list = []

        for e in classes_dict.keys():
            for a in classes_dict[e]['classes'][0:]:
                # print(a)
                cls = f'.{a}' 
                classes_list.append(cls)
     
        print(css)
        print(type(css))
        sheet = cssutils.parseString(all_page_css)
            # print(sheet.selectorText)

        try:
            rules = ""
            classes_match = 0
            for rule in sheet:
                print('For loop start.')
                if hasattr(rule, 'selectorText'):
                    # print(f"selector:{rule.selectorText}")
                    selector = rule.selectorText
                    print(selector)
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
            print(f'Total {classes_match} match')           
            # for rule in rules:
        
            return rules
        except Exception as e:
            print(f'An error occured {e}')

    
    async def save_element_with_original_styles(self, element_data):
        """Original classes ke saath exact same output generate karta hai"""
        print('file save fuction run huaa....')
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        element_name = f"{element_data['tag']}_{element_data['id'] or 'element'}"
        filename = f"extracted_{element_name}_{timestamp}.html"
        
        os.makedirs("downloads", exist_ok=True)
        filepath = f"downloads/{filename}"
        
        # Extract page ke original CSS rules

        all_page_css = await self.extract_all_page_css()

        soup = BeautifulSoup(element_data['html'], 'html.parser')
        html = soup.prettify()
        print(html)

        print("Page ki css extract kar li hai...")
        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Extracted {element_data['tag']} Element</title>
            <style>
                /* All page CSS */

                {"".join([css for css in all_page_css])}
                
                /* ORIGINAL PAGE CSS RULES */
               
                
                /* Global preview styles */
                body {{
                    font-family: Arial, sans-serif;
                    padding: 20px;
                    background: #f5f5f5;
                    margin: 0;
                }}
            </style>
        </head>
        <body>
            <div class="preview-container">
                <h2>Live Preview (EXACT Original Appearance)</h2>
                <div class="live-preview">
                    <!-- ORIGINAL ELEMENT WITH ORIGINAL CLASSES -->
                   
                    {html}
                </div>
            </div>
        </body>
        </html>
            """
        print('Creating file.......')
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ EXACT REPLICA SAVED: {filepath}")
        return filepath
        
    async def main(self):
        async with async_playwright() as playwright:    # playwright context start kiya.
            await self.run_browser(playwright)         # playwright object ke sath me run_browser function call kiya.
            await self.highlight_element()
            await self.Extract_html_css()
            await self.browser.close() 


obj = MyExtractor()
asyncio.run(obj.main())


        
