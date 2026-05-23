from flask import Flask, jsonify
from calculator import add, divide

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "AutonomixForge Test Backend"
    })


@app.route("/calculate")
def calculate():
    result = divide(10, 0)

    return jsonify({
        "result": result
    })


if __name__ == "__main__":
    app.run(debug=True)