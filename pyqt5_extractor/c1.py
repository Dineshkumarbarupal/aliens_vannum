# yha code ek spacific website se element ke data co scrap kar raha hai lekin yah us tarh se kam nhi kar raha jis tarha se mai karana chahata hu ya jis tarh anil bhaiya bol rahe hai. 

from PyQt5.QtWidgets import QApplication
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtWebChannel import QWebChannel
from PyQt5.QtCore import QObject, pyqtSlot, QUrl
import sys

class Handler(QObject):
    @pyqtSlot(str)
    def elementClicked(self, html):
        print("Element Clicked:\n", html)
        with open("scraped_element.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("✅ Saved to scraped_element.html")

app = QApplication(sys.argv)
view = QWebEngineView()

channel = QWebChannel()
handler = Handler()
channel.registerObject("handler", handler)
view.page().setWebChannel(channel)

# Inject JavaScript to capture clicks
js_code = """
new QWebChannel(qt.webChannelTransport, function(channel) {
    handler = channel.objects.handler;
    document.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        let el = e.target;
        handler.elementClicked(el.outerHTML);
    }, true);
});
"""

def on_load_finished():
    view.page().runJavaScript("""
        var script = document.createElement('script');
        script.src = 'qrc:///qtwebchannel/qwebchannel.js';
        script.onload = function() {
            %s
        };
        document.head.appendChild(script);
    """ % js_code)

view.loadFinished.connect(on_load_finished)

# 👉 Load your desired webpage
view.load(QUrl("https://www.wikipedia.org"))
view.show()

sys.exit(app.exec_())
