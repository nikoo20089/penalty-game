from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Very simple in-memory high score (resets when server restarts)
HIGH_SCORE = 0

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit_score", methods=["POST"])
def submit_score():
    global HIGH_SCORE
    data = request.get_json()
    score = data.get("score", 0)
    if score > HIGH_SCORE:
        HIGH_SCORE = score
    return jsonify({"high_score": HIGH_SCORE})

@app.route("/high_score")
def get_high_score():
    return jsonify({"high_score": HIGH_SCORE})

if __name__ == "__main__":
    app.run(debug=True)
