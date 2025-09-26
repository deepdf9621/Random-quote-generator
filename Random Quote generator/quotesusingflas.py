from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return "✨ Welcome to Random Quote Generator API ✨"

@app.route("/quote")
def quote():
    try:
        response = requests.get("https://zenquotes.io/api/random")
        if response.status_code == 200:
            data = response.json()[0]
            return jsonify({
                "quote": data["q"],
                "author": data["a"]
            })
        else:
            return jsonify({"error": "Could not fetch quote"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
