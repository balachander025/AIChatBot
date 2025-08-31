import os
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")
chat = model.start_chat()

# Flask app
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")   


@app.route("/chat", methods=["POST"])
def chatbot():
    user_input = request.json["message"]
    response = chat.send_message(user_input)

    if response.candidates and response.candidates[0].content.parts:
        bot_reply = response.candidates[0].content.parts[0].text
    else:
        bot_reply = "Sorry, I didn't understand that."

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
