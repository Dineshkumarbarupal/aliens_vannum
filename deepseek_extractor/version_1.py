
import asyncio
import json
import os
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import cssutils
import logging
from urllib.parse import urljoin

# CSSUtils warnings suppress करें
cssutils.log.setLevel(logging.CRITICAL)

class WebElementExtractor:
    def __init__(self):
        self.browser = None
        self.page = None
        self.context = None
        self.selected_element = None
        
    async def setup_browser(self):
        """Browser setup करें"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(
            headless=False,
            args=['--disable-web-security']
        ) 
        self.context = await self.browser.new_context(
            viewport={'width': 1500, 'height': 720},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        )
        self.page = await self.context.new_page()
        
        # Highlight और click capture के लिए JavaScript inject करें
        await self.page.add_init_script("""
            window.selectedElement = null;
            window.elementClickHandler = null;
            
            // Mouse hover पर highlight
            function highlightElement(e) {
                if (window.selectedElement && window.selectedElement.style) {
                    window.selectedElement.style.outline = '';
                    window.selectedElement.style.backgroundColor = '';
                }
                window.selectedElement = e.target;
                e.target.style.outline = '2px solid red !important';
                e.target.style.backgroundColor = 'rgba(255, 0, 0, 0.1) !important';
            }
            
            // Mouse out पर highlight remove
            function removeHighlight(e) {
                if (e.target === window.selectedElement && window.selectedElement.style) {
                    e.target.style.outline = '';
                    e.target.style.backgroundColor = '';
                }
            }
            
            // Click पर element capture
            function captureElement(e) {
                e.preventDefault();
                e.stopPropagation();
                
                if (window.selectedElement) {
                    // Permanent highlight for selected element
                    window.selectedElement.style.outline = '3px solid blue !important';
                    window.selectedElement.style.backgroundColor = 'rgba(0, 0, 255, 0.2) !important';
                    
                    // Element information collect करें
                    const elementInfo = {
                        html: window.selectedElement.outerHTML,
                        tagName: window.selectedElement.tagName,
                        classes: Array.from(window.selectedElement.classList),
                        id: window.selectedElement.id,
                        attributes: Array.from(window.selectedElement.attributes).map(attr => ({
                            name: attr.name,
                            value: attr.value
                        }))
                    };
                    
                    console.log('Element captured:', elementInfo.tagName);
                    
                    // Python को data send करें
                    if (window.elementClickHandler) {
                        window.elementClickHandler(JSON.stringify(elementInfo));
                    }
                }
            }
            
            // Event listeners add करें
            document.addEventListener('mouseover', highlightElement);
            document.addEventListener('mouseout', removeHighlight);
            document.addEventListener('click', captureElement, true);
        """)
        
        return playwright
        
    async def element_click_handler(self, data):
        """Element click होने पर handle करें"""
        try:
            element_data = json.loads(data)
            self.selected_element = element_data
            print(f"\n✅ Element selected: {element_data['tagName']}")
            
            # HTML और CSS extract करें
            await self.extract_and_save_element()
        except Exception as e:
            print(f"❌ Error handling element click: {e}")
        
    async def extract_and_save_element(self):
        """Selected element की HTML और CSS extract करें"""
        if not self.selected_element:
            print("❌ No element selected")
            return
            
        try:
            # Current page का HTML लें
            page_html = await self.page.content()
            soup = BeautifulSoup(page_html, 'html.parser')
            
            # Selected element को BeautifulSoup में find करें
            selected_html = self.selected_element['html']
            element_soup = BeautifulSoup(selected_html, 'html.parser')
            selected_element_soup = element_soup.find(self.selected_element['tagName'].lower())
            
            if not selected_element_soup:
                print("❌ Element नहीं मिला")
                return
                
            # CSS extract करें
            css_rules = await self.extract_css_for_element_improved(selected_element_soup)
            
            # Clean HTML file save करें (sirf element preview)
            await self.save_clean_element_preview(selected_element_soup, css_rules)
            
        except Exception as e:
            print(f"❌ Extraction error: {e}")
        
    async def extract_css_for_element_improved(self, element):
        """Improved CSS extraction method"""
        css_rules = []
        
        try:
            # Playwright का use करके computed style लें
            element_selector = await self.generate_element_selector(element)
            if element_selector:
                # JavaScript के through styles extract करें
                styles = await self.page.evaluate("""
                    (selector) => {
                        try {
                            const element = document.querySelector(selector);
                            if (!element) return null;
                            
                            const computedStyle = window.getComputedStyle(element);
                            const styles = {};
                            for (let i = 0; i < computedStyle.length; i++) {
                                const prop = computedStyle[i];
                                styles[prop] = computedStyle.getPropertyValue(prop);
                            }
                            return styles;
                        } catch (e) {
                            return null;
                        }
                    }
                """, element_selector)
                
                if styles:
                    # Convert styles to CSS rules - Python syntax का use करें
                    css_text = ""
                    for prop, value in styles.items():
                        # Python में condition check करें
                        if (value and value != 'none' and value != 'auto' 
                            and not prop.startswith('-webkit-')):
                            # Convert camelCase to kebab-case
                            prop_kebab = ''.join(
                                ['-' + c.lower() if c.isupper() else c for c in prop]
                            ).lstrip('-')
                            css_text += f"  {prop_kebab}: {value};\n"
                    
                    if css_text:
                        css_rules.append({
                            'selector': element_selector,
                            'styles': css_text.strip()
                        })
                        
        except Exception as e:
            print(f"⚠️ CSS extraction warning: {e}")
            
        return css_rules
    
    async def generate_element_selector(self, element):
        """Element के लिए unique selector generate करें"""
        try:
            if self.selected_element.get('id'):
                return f"#{self.selected_element['id']}"
                
            if self.selected_element.get('classes'):
                classes = '.'.join(self.selected_element['classes'])
                if classes:
                    return f".{classes}"
                    
            # Basic tag selector as fallback
            return self.selected_element['tagName'].lower()
            
        except Exception:
            return "div"  # Default fallback
    
    async def extract_all_css_from_page(self):
        """Page के सभी CSS stylesheets extract करें"""
        all_css = []
        
        try:
            # Internal stylesheets
            internal_css = await self.page.evaluate("""
                () => {
                    const styles = [];
                    document.querySelectorAll('style').forEach(style => {
                        if (style.textContent) {
                            styles.push(style.textContent);
                        }
                    });
                    return styles;
                }
            """)
            
            all_css.extend(internal_css)
            
            # External stylesheets
            external_links = await self.page.query_selector_all('link[rel="stylesheet"]')
            for link in external_links:
                try:
                    href = await link.get_attribute('href')
                    if href:
                        full_url = urljoin(await self.page.url, href)
                        # Playwright request का use करें
                        response = await self.page.context.request.get(full_url)
                        if response.status == 200:
                            css_content = await response.text()
                            all_css.append(css_content)
                except Exception as e:
                    print(f"⚠️ External CSS load warning: {e}")
                    continue
                    
        except Exception as e:
            print(f"⚠️ CSS collection warning: {e}")
            
        return all_css
    
    async def save_clean_element_preview(self, element, css_rules):
        """Sirf element ka clean preview save करें - no extra information"""
        try:
            # Output directory बनाएँ
            os.makedirs('extracted_elements', exist_ok=True)
            
            # All CSS from page collect करें
            all_page_css = await self.extract_all_css_from_page()
            
            # Clean HTML template - sirf element aur uska CSS
            html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Element Preview</title>
    <style>
        /* Original Page Styles */
        {"".join([css for css in all_page_css])}
        
        /* Extracted Element Specific CSS */
        {"".join([f"{rule['selector']} {{\n{rule['styles']}\n}}\n" for rule in css_rules])}
        
        /* Basic body styling for preview */
        body {{
            margin: 0;
            padding: 20px;
            background: white;
        }}
    </style>
</head>
<body>
    {element.prettify() if hasattr(element, 'prettify') else str(element)}
</body>
</html>"""
            
            # File save करें
            filename = f"extracted_elements/element_{len(os.listdir('extracted_elements')) + 1}.html"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_template)
                
            print(f"✅ Clean element saved to: {filename}")
            print(f"📁 File location: {os.path.abspath(filename)}")
            
        except Exception as e:
            print(f"❌ Error saving element: {e}")
    
    async def start_extraction(self, url):
        """Main extraction process start करें"""
        playwright = await self.setup_browser()
        
        try:
            # Element click handler setup करें
            await self.page.expose_function('elementClickHandler', self.element_click_handler)
            await self.page.evaluate("""() => {
                window.elementClickHandler = window.elementClickHandler;
            }""")
            
            # Website load करें
            print(f"🌐 Loading website: {url}")
            await self.page.goto(url, wait_until='networkidle', timeout=60000)
            
            print("\n" + "="*50)
            print("🚀 READY TO EXTRACT ELEMENTS!")
            print("="*50)
            print("📝 Instructions:")
            print("  1. Mouse hover करें किसी भी element पर")
            print("  2. Element red color में highlight होगा")
            print("  3. Click करें element को select करने के लिए")
            print("  4. Clean HTML file automatically save हो जाएगा")
            print("  5. Process stop करने के लिए Ctrl+C दबाएं")
            print("="*50 + "\n")
            
            # Wait for user to stop
            print("⏳ Extraction active... Press Ctrl+C to stop")
            while True:
                await asyncio.sleep(1)
                    
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            print("\n🛑 Closing browser...")
            await self.browser.close()
            await playwright.stop()

async def main():
    """Main function"""
    print("🎯 Clean Element Extractor")
    print("="*40)
    
    try:
        # User से URL input लें
        url = input("Enter website URL (e.g., https://example.com): ").strip()
        
        if not url:
            url = "https://www.google.com/travel/?dest_src=al&authuser=0"  # Default
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        extractor = WebElementExtractor()
        await extractor.start_extraction(url)
        
    except KeyboardInterrupt:
        print("\n👋 Program terminated by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")

if __name__ == "__main__":
    asyncio.run(main())