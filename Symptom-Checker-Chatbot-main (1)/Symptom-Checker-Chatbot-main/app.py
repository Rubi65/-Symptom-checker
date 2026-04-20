from flask import Flask, render_template, request, jsonify, redirect, session
from flask_cors import CORS
from chat import get_response

app = Flask(__name__)
CORS(app)
app.secret_key = "secret123"

# User database (Temporary memory-te thakbe)
users = {"admin": "1234"}

@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("base.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in users:
            return "User already exists! ❌"
        users[username] = password
        return redirect("/login")
    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in users and users[username] == password:
            session["user"] = username
            return redirect("/")
        return "Invalid Login ❌"
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

@app.post("/predict")
def predict():
    if "user" not in session:
        return jsonify({"answer": "Please login first"})
    text = request.get_json().get("message")
    response = get_response(text)
    return jsonify({"answer": response})

if __name__ == "__main__":
    app.run(debug=True)