from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify(message="Hello, Flask!")

@app.get("/user/<name>")
def greetings(name):
    return jsonify(message=f"Hello, {name}!")


def main() -> None:
    app.run()
