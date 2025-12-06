from flask import Flask, render_template, request, jsonify
from chatbot.bot import SimpleChatBot

app = Flask(__name__)
bot = SimpleChatBot()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chat_response():
    user_msg = request.json.get("message")
    reply = bot.get_response(user_msg)
    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(debug=True)
