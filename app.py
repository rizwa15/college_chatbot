from flask import Flask, render_template, request, jsonify
from responses import get_response
import nltk

# Ensure NLTK data (if needed)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Other pages
@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/courses")
def courses():
    return render_template("courses.html")

@app.route("/admissions")
def admissions():
    return render_template("admissions.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# Chatbot API endpoint
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
