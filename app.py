from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key) if api_key else None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        if not client:
            return jsonify({"reply": "Gemini API Key missing aahe."}), 500

        data = request.get_json()
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"reply": "Please message type kara."}), 400

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=message
        )

        return jsonify({"reply": response.text})

    except Exception as e:
        print("NOVA Error:", e)
        return jsonify({
            "reply": "NOVA AI connect hot nahi. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)