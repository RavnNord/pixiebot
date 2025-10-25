from flask import Flask, request, jsonify
import openai, os

app = Flask(__name__)
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data.get("message", "")
    
    completion = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Ты — помощник фотографа. Отвечай просто, дружелюбно и по сути."},
            {"role": "user", "content": msg}
        ]
    )

    reply = completion.choices[0].message.content.strip()
    return jsonify({"reply": reply})

@app.route("/")
def home():
    return "PixieBot is running."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
