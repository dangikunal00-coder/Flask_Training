from flask import Flask, render_template, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "monis_bhai"

# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

# db = SQLAlchemy(app)

# class User(db.Model):
#     id = db.Column(db.Integer, primary_key = True)
#     name = db.Column(db.String(20))
#     email = db.Column(db.String(20))
#     password = db.Column(db.String(20))
    
def check_user(func):
    def wrapper(name):
        if name != "admin":
            return "invalid user"
        return func(name)
    return wrapper
    
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login/<name>")
def login(name):
    if name == "admin":
        session ["user"] = "admin"
        return redirect (url_for("dashboard"))
    
    return "Invalid User"



@app.route("/dashboard")
def dashboard():
    if "user" in session:
        user = session.get("user")
        return f"This Dashboard is for : {user}"
    return "Not eligible for this page "


@app.route("/logout")
def logout():
    session.pop("user")
    return f"Session closed X"

if __name__ == "__main__":
    # with app.app_context():
    #     db.create_all()
        
    app.run(debug=True)