from flask import Flask, render_template, request, jsonify, session
from flask_session import Session
import google.generativeai as genai

app = Flask(__name__)
app.secret_key = "AIzaSyAeu61kraLAVQyw8vpiuADBjCP-M5BBKv0"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# ====== API CONFIGURATION ======
API_KEY = "AIzaSyAeu61kraLAVQyw8vpiuADBjCP-M5BBKv0"  # Replace with your Gemini API key
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat():
    user_message = request.json.get("msg")

    if not user_message:
        return jsonify({"reply": "Please type something!"})

    # Initialize conversation history if it doesn't exist
    if "history" not in session:
        session["history"] = []

    # Add user input
    session["history"].append(f"User: {user_message}")

    # Prepare full conversation context
    conversation_text = "\n".join(session["history"])

    # Generate AI response
    try:
        response = model.generate_content(conversation_text)
        bot_reply = response.text.strip()
    except Exception as e:
        bot_reply = f"⚠️ Error: {str(e)}"

    # Save bot reply to history
    session["history"].append(f"Bot: {bot_reply}")
    session.modified = True

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
