from flask import Flask, jsonify

import octave

app = Flask(__name__)

# Limits keep results exact (Octave uses doubles) and requests fast
MAX_FACTORIAL = 20
MAX_FIBONACCI = 75


@app.route("/")
def index():
    return jsonify(status="API working!")


@app.route("/factorial/<int:number>")
def factorial(number):
    if number > MAX_FACTORIAL:
        return jsonify(error=f"number must be between 0 and {MAX_FACTORIAL}"), 400
    return jsonify(octave.factorial(number))


@app.route("/fibonacci/<int:number>")
def fibonacci(number):
    if not 1 <= number <= MAX_FIBONACCI:
        return jsonify(error=f"number must be between 1 and {MAX_FIBONACCI}"), 400
    return jsonify(octave.fibonacci(number))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
