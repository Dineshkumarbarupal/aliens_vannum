from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
import json

class ElementHighlighter:
    def __init__(self):
        # Chrome driver setup
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
        
    def inject_highlight_script(self):
        """JavaScript inject karta hai webpage me element highlight ke liye"""
        highlight_script = """
        // Highlight style create karo
        const highlightStyle = document.createElement('style');
        highlightStyle.innerHTML = `
            .element-highlight {
                outline: 3px solid red !important;
                background-color: rgba(255, 0, 0, 0.2) !important;
                box-shadow: 0 0 10px red !important;
            }
        `;
        document.head.appendChild(highlightStyle);
        
        // Current highlighted element
        let currentElement = null;
        
        // Mouseover event listener
        document.addEventListener('mouseover', function(e) {
            if (currentElement) {
                currentElement.classList.remove('element-highlight');
            }
            currentElement = e.target;
            currentElement.classList.add('element-highlight');
        });
        
        // Mouseout event listener
        document.addEventListener('mouseout', function(e) {
            if (currentElement && e.target === currentElement) {
                currentElement.classList.remove('element-highlight');
                currentElement = null;
            }
        });
        
        // Click event listener - data collect karega
        document.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            
            const element = e.target;
            const elementData = {
                tag: element.tagName,
                id: element.id || '',
                class: element.className || '',
                html: element.outerHTML,
                css: window.getComputedStyle(element).cssText,
                xpath: getXPath(element),
                position: {
                    x: e.clientX,
                    y: e.clientY
                },
                timestamp: new Date().toISOString()
            };
            
            // Data window object me store karo
            window.lastClickedElement = elementData;
            
            // Highlight hatayo
            if (currentElement) {
                currentElement.classList.remove('element-highlight');
            }
        });
        
        // XPath nikalne ka function
        function getXPath(element) {
            if (element.id !== '') return '//*[@id="' + element.id + '"]';
            if (element === document.body) return '/html/body';
            
            let ix = 0;
            const siblings = element.parentNode.childNodes;
            
            for (let i = 0; i < siblings.length; i++) {
                const sibling = siblings[i];
                if (sibling === element) {
                    return getXPath(element.parentNode) + '/' + element.tagName.toLowerCase() + '[' + (ix + 1) + ']';
                }
                if (sibling.nodeType === 1 && sibling.tagName === element.tagName) {
                    ix++;
                }
            }
        }
        """
        
        # JavaScript inject karo
        self.driver.execute_script(highlight_script)
    
    def save_element_data(self, element_data, filename="element_data.txt"):
        """Element ka data file me save karta hai"""
        with open(filename, 'a', encoding='utf-8') as f:
            f.write("=" * 50 + "\\n")
            f.write(f"Timestamp: {element_data['timestamp']}\\n")
            f.write(f"Tag: {element_data['tag']}\\n")
            f.write(f"ID: {element_data['id']}\\n")
            f.write(f"Class: {element_data['class']}\\n")
            f.write(f"Position: X={element_data['position']['x']}, Y={element_data['position']['y']}\\n")
            f.write(f"XPath: {element_data['xpath']}\\n")
            f.write("\\nHTML:\\n")
            f.write(element_data['html'] + "\\n")
            f.write("\\nCSS:\\n")
            f.write(element_data['css'] + "\\n")
            f.write("\\n" + "=" * 50 + "\\n\\n")
    
    def start_highlighting(self, url):
        """Main function jo highlighting start karta hai"""
        try:
            # Website open karo
            self.driver.get(url)
            print(f"Website opened: {url}")
            print("Ab aap kisi bhi element par hover kar sakte hain - wo highlight hoga!")
            print("Element par click karo to uska data save ho jayega!")
            print("Exit karne ke liye Ctrl+C dabaen")
            
            # Highlight script inject karo
            self.inject_highlight_script()
            
            while True:
                try:
                    # Check karo agar koi element click hua hai
                    element_data = self.driver.execute_script("return window.lastClickedElement;")
                    
                    if element_data:
                        # Data save karo
                        self.save_element_data(element_data)
                        print(f"Element data saved! Tag: {element_data['tag']}")
                        
                        # Reset karo
                        self.driver.execute_script("window.lastClickedElement = null;")
                    
                    time.sleep(0.5)
                    
                except KeyboardInterrupt:
                    print("\\nProgram band kiya ja raha hai...")
                    break
                    
        except Exception as e:
            print(f"Error: {e}")
        
        finally:
            # Driver close karo
            self.driver.quit()
            print("Browser band ho gaya!")

# Main execution
if __name__ == "__main__":
    highlighter = ElementHighlighter()
    
    # Website URL input lo
    url = input("Website URL enter karen: ").strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    # Highlighting start karo
    highlighter.start_highlighting(url)