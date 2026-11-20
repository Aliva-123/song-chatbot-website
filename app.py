from flask import Flask, render_template, request, jsonify
from chatbot import SongRecommenderBot
app = Flask(__name__)
bot = SongRecommenderBot()
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    result = bot.get_response(user_message)
    return jsonify(result)

if __name__ == "__main__":
    from flask import Flask, render_template, request, jsonify
from chatbot import SongRecommenderBot
app = Flask(__name__)
bot = SongRecommenderBot()
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    result = bot.get_response(user_message)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

