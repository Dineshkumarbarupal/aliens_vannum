from flask import Flask, request    # Flask lightweight web framwork hai jo api banane ke kam aata hai. Request js se aaye data ko lene ke liye use hota hai.
from flask_cors import CORS    # cross origin resource sharing (Taki browser ki js se yha api call kar sake)
import os   # File system ke sath kam karne ke liye.
from datetime import datetime   # File name me time add karne ke liye.

app = Flask(__name__)   # Flask application ka main object create karne ke liye.
CORS(app)  # ये जरूरी है cross-origin requests (JS से आने वाली) allow करने के लिए

SAVE_DIR = "saved_elements"  # Folder ka name hai jisme sari html save hogi.
os.makedirs(SAVE_DIR, exist_ok=True)  # agar folder nhi hai to bana do, agar hai to error mat do. 

@app.route("/save", methods=["POST"])  # yha api rout banata hai.
def save_element():                    # jab koi post request http://localhost:5000/save par bheji jati hai tab yaha fuction call hota hai.
    data = request.get_json()         # post request ki body me bheja gaya json data milata hai.
    if not data:                      # agar nhi mila to if statment error dega.
        return {"error": "No data received"}, 400

    html = data.get("html", "")     # yah json data se html or css key nikalta hai agar empty ho to khali str deta hai.    
    css = data.get("css", "")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # File name ke liye time based unique id generate  karta hai.
    html_path = os.path.join(SAVE_DIR, f"element_{timestamp}.html")  # os.path.join() isase safe path banata hai
    css_path = os.path.join(SAVE_DIR, f"element_{timestamp}.css")

    with open(html_path, "w", encoding="utf-8") as f:  # yha html file ko create karta hai.
        f.write(html)
    with open(css_path, "w", encoding="utf-8") as f:   # yha css file ko create karta hai.
        f.write(css)

    print(f"✅ Saved: {html_path} and {css_path}")  # console me massege print karta hai.
    return {"status": "success", "message": "Element saved successfully"}   # yha browser ko json response return karta hai.

if __name__ == "__main__":
    app.run(port=5000, debug=True)  # Flask server ko run karata hai.  debug=True agar code me changes kiye jate hai to server auto reload ho jata hai.
