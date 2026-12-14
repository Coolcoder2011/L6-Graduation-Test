from flask import Flask, render_template, jsonify, redirect, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.secret_key = "34M4N4Z8343BN"

database = SQLAlchemy(app)


app = Flask(__name__)

class User(database.Model):
    id = database.Column(database.Integer, primary_key=True)
    username = database.Column(database.String(40), unique=True, nullable=False)
    password = database.Column(database.String(50), unique=True, nullable=False)

    def __repr__(self):
        return "<User%r>"%self.username 

    
@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        return render_template("login.html", message="Not avalible right now")
    elif request.method == "GET":
        return render_template("login.html")
    
    return 405


@app.route("/signup", methods=["POST", "GET"])
def signup():
    if request.method == "POST":
        return render_template("signup.html", message="Not avalible right now")
    elif request.method == "GET":
        return render_template("signup.html")
    
    return 405



if __name__ == "__main__":
    app.run("0.0.0.0", 8080, debug=True)