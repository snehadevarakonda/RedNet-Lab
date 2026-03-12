from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Vulnerable Flask App"

@app.route("/debug")
def debug():
    user_input = request.args.get("input")
    return f"You entered: {user_input}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
