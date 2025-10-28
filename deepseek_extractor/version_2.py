import asyncio
import os
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import cssutils
import logging

# CSSUtils warnings suppress करें
cssutils.log.setLevel(logging.CRITICAL)

class PurePythonElementExtractor:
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
        return playwright
        
    async def enable_mouse_tracking(self):
        """Mouse tracking enable करें pure Python से"""
        # Mouse move events capture करें
        await self.page.mouse.move(0, 0)
        
        print(" Mouse tracking enabled - Hover over elements to see coordinates")
    
    async def get_element_at_position(self, x, y):
        """Specific position par element find करें"""
        try:
            element_info = await self.page.evaluate("""(x, y) => {
                const element = document.elementFromPoint(x, y);
                if (!element) return null;
                
                return {
                    html: element.outerHTML,
                    tagName: element.tagName,
                    classes: Array.from(element.classList),
                    id: element.id || '',
                    rect: element.getBoundingClientRect()
                };
            }""", x, y)
            
            return element_info
        except Exception as e:
            print(f"❌ Element detection error: {e}")
            return None
    
    async def highlight_element(self, element_info):
        """Element को highlight करें"""
        if not element_info:
            return
            
        try:
            await self.page.evaluate("""(elementInfo) => {
                // Pehle sab highlights clear karo
                document.querySelectorAll('.python-highlight').forEach(el => {
                    el.style.outline = '';
                    el.classList.remove('python-highlight');
                });
                
                // Naya element find karo aur highlight karo
                let element = null;
                
                if (elementInfo.id) {
                    element = document.getElementById(elementInfo.id);
                }
                
                if (!element && elementInfo.classes.length > 0) {
                    const selector = '.' + elementInfo.classes.join('.');
                    element = document.querySelector(selector);
                }
                
                if (!element) {
                    // Position se element find karo
                    const rect = elementInfo.rect;
                    element = document.elementFromPoint(
                        rect.left + rect.width / 2,
                        rect.top + rect.height / 2
                    );
                }
                
                if (element) {
                    element.style.outline = '3px solid red !important';
                    element.style.backgroundColor = 'rgba(255, 0, 0, 0.2) !important';
                    element.classList.add('python-highlight');
                }
            }""", element_info)
            
        except Exception as e:
            print(f"⚠️ Highlight error: {e}")
    
    async def wait_for_click(self):
        """User ke click ka wait करें और clicked element return करें"""
        print("🖱️  Kisi element par click karo...")
        
        try:
            # Click event wait करें
            click_info = await self.page.evaluate("""() => {
                return new Promise((resolve) => {
                    const handleClick = (e) => {
                        e.preventDefault();
                        e.stopPropagation();
                        
                        const element = e.target;
                        const rect = element.getBoundingClientRect();
                        
                        resolve({
                            html: element.outerHTML,
                            tagName: element.tagName,
                            classes: Array.from(element.classList),
                            id: element.id || '',
                            x: e.clientX,
                            y: e.clientY,
                            rect: {
                                top: rect.top,
                                left: rect.left,
                                width: rect.width,
                                height: rect.height
                            }
                        });
                        
                        // Handler remove karo after first click
                        document.removeEventListener('click', handleClick, true);
                    };
                    
                    document.addEventListener('click', handleClick, true);
                    
                    // 2 minute timeout
                    setTimeout(() => {
                        document.removeEventListener('click', handleClick, true);
                        resolve(null);
                    }, 120000);
                });
            }""")
            
            return click_info
            
        except Exception as e:
            print(f"❌ Click wait error: {e}")
            return None
    
    async def start_mouse_preview(self):
        """Real-time mouse preview show करें"""
        print("🔍 Mouse coordinates preview started...")
        print("Move your mouse around to see element detection")
        
        try:
            # Real-time mouse position tracking
            await self.page.expose_function('pythonMouseMove', self.handle_mouse_move)
            
            await self.page.evaluate("""() => {
                let lastElement = null;
                
                document.addEventListener('mousemove', (e) => {
                    // Throttle mouse events
                    if (lastElement) {
                        lastElement.style.outline = '';
                        lastElement.style.backgroundColor = '';
                    }
                    
                    const element = e.target;
                    element.style.outline = '2px solid blue !important';
                    element.style.backgroundColor = 'rgba(0, 0, 255, 0.1) !important';
                    lastElement = element;
                    
                    // Python ko coordinates send karo
                    window.pythonMouseMove(e.clientX, e.clientY, element.tagName);
                });
            }""")
            
        except Exception as e:
            print(f"⚠️ Mouse preview error: {e}")
    
    async def handle_mouse_move(self, x, y, tag_name):
        """Mouse move events handle करें"""
        # Real-time feedback de sakte hain, but currently just display
        if int(x) % 50 == 0:  # Throttle output
            print(f" Mouse at: ({x}, {y}) - Over: {tag_name}")
    
    async def extract_element_info(self, click_info):
        """Clicked element ki information extract करें"""
        if not click_info:
            return None
            
        try:
            # Element parse करें
            soup = BeautifulSoup(click_info['html'], 'html.parser')
            element = soup.find(click_info['tagName'].lower())
            
            if not element:
                return None
            
            # CSS extract करें
            css_rules = await self.extract_element_css(click_info)
            
            element_info = {
                'element': element,
                'tag_name': click_info['tagName'],
                'classes': click_info['classes'],
                'id': click_info['id'],
                'css_rules': css_rules,
                'position': {
                    'x': click_info['x'],
                    'y': click_info['y']
                }
            }
            
            return element_info
            
        except Exception as e:
            print(f"❌ Element extraction error: {e}")
            return None
    
    async def extract_element_css(self, click_info):
        """Element ke liye CSS extract करें"""
        css_rules = []
        
        try:
            computed_styles = await self.page.evaluate("""(tagName, classes, id) => {
                try {
                    let element = null;
                    
                    if (id) {
                        element = document.getElementById(id);
                    }
                    
                    if (!element && classes.length > 0) {
                        const selector = '.' + classes.join('.');
                        element = document.querySelector(selector);
                    }
                    
                    if (!element) {
                        element = document.querySelector(tagName.toLowerCase());
                    }
                    
                    if (element) {
                        const computed = getComputedStyle(element);
                        const styles = {};
                        for (let i = 0; i < computed.length; i++) {
                            const prop = computed[i];
                            styles[prop] = computed.getPropertyValue(prop);
                        }
                        return styles;
                    }
                    return null;
                } catch (e) {
                    return null;
                }
            }""", click_info['tagName'], click_info['classes'], click_info['id'])
            
            if computed_styles:
                css_text = ""
                for prop, value in computed_styles.items():
                    if (value and value != 'none' and value != 'auto' 
                        and not prop.startswith('-webkit-')):
                        prop_kebab = ''.join(
                            ['-' + c.lower() if c.isupper() else c for c in prop]
                        ).lstrip('-')
                        css_text += f"  {prop_kebab}: {value};\n"
                
                if css_text:
                    selector = self.generate_css_selector(click_info)
                    css_rules.append({
                        'selector': selector,
                        'styles': css_text.strip()
                    })
                    
        except Exception as e:
            print(f"⚠️ CSS extraction warning: {e}")
            
        return css_rules
    
    def generate_css_selector(self, click_info):
        """CSS selector generate करें"""
        if click_info['id']:
            return f"#{click_info['id']}"
        elif click_info['classes']:
            return f".{'.'.join(click_info['classes'])}"
        else:
            return click_info['tagName'].lower()
    
    async def extract_all_page_css(self):
        """Page ke saare CSS extract करें"""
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
            
        except Exception as e:
            print(f"⚠️ Page CSS extraction warning: {e}")
            
        return all_css
    
    async def save_clean_element(self, element_info):
        """Sirf element ka clean HTML file save करें"""
        try:
            os.makedirs('extracted_elements', exist_ok=True)
            
            all_page_css = await self.extract_all_page_css()
            
            html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Element Preview</title>
    <style>
        /* Page Styles */
        {"".join([css for css in all_page_css])}
        
        /* Element Specific CSS */
        {"".join([f"{rule['selector']} {{\n{rule['styles']}\n}}\n" for rule in element_info['css_rules']])}
        
        body {{
            margin: 0;
            padding: 20px;
            background: white;
        }}
    </style>
</head>
<body>
    {element_info['element'].prettify() if hasattr(element_info['element'], 'prettify') else str(element_info['element'])}
</body>
</html>"""
            
            filename = f"extracted_elements/element_{len(os.listdir('extracted_elements')) + 1}.html"
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_template)
                
            print(f"✅ Clean element saved to: {filename}")
            print(f"📁 File location: {os.path.abspath(filename)}")
            
        except Exception as e:
            print(f"❌ Error saving element: {e}")
    
    async def start_extraction(self, url):
        """Main extraction process"""
        playwright = await self.setup_browser()
        
        try:
            # Website load करें
            print(f"🌐 Loading website: {url}")
            await self.page.goto(url, wait_until='networkidle', timeout=60000)
            
            # Mouse tracking enable करें
            await self.enable_mouse_tracking()
            
            print("\n" + "="*60)
            print("🚀 PURE PYTHON ELEMENT EXTRACTOR READY!")
            print("="*60)
            print("📝 Pure Python Instructions:")
            print("  1. Mouse le ja kar kisi element par hover karo")
            print("  2. Element blue color mein highlight hoga")
            print("  3. Click karo element select karne ke liye") 
            print("  4. Element automatically capture ho jayega")
            print("  5. Clean HTML file save ho jayegi")
            print("  6. Process stop karne ke liye Ctrl+C dabao")
            print("="*60 + "\n")
            
            # Mouse preview start karo
            await self.start_mouse_preview()
            
            element_count = 0
            while True:
                # Click wait karo
                click_info = await self.wait_for_click()
                
                if click_info:
                    # Element highlight karo
                    await self.highlight_element(click_info)
                    
                    # Element information extract karo
                    element_info = await self.extract_element_info(click_info)
                    
                    if element_info:
                        # Save karo
                        await self.save_clean_element(element_info)
                        element_count += 1
                        
                        print(f"✅ Element {element_count} successfully captured!")
                    
                    # Continue prompt
                    user_input = input("\n⏭️  Kya aur element capture karna hai? (y/n): ").strip().lower()
                    if user_input != 'y':
                        break
                else:
                    print("❌ Click capture nahi ho paya")
                    
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            print("\n🛑 Closing browser...")
            await self.browser.close()
            await playwright.stop()

async def main():
    """Main function"""
    print("🎯 Pure Python Element Extractor")
    print("="*40)
    
    try:
        url = input("Enter website URL: ").strip()
        
        if not url:
            url = "https://www.google.com/travel/?dest_src=al&authuser=0"
            
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        extractor = PurePythonElementExtractor()
        await extractor.start_extraction(url)
        
    except KeyboardInterrupt:
        print("\n👋 Program terminated by user")
    except Exception as e:
        print(f"❌ Fatal error: {e}")

if __name__ == "__main__":
    asyncio.run(main())