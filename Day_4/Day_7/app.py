from flask import Flask, render_template, session, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20))
    email = db.Column(db.String(20))
    password = db.Column(db.String(20))
    
    
@app.route("/")
def home():
    return "HOME"

@app.route("/login/<name>")
def login(name):
    if name == "admin":
        session ["user"] = "admin"
        return redirect ("dashboard")
    
    return "Invalid User"

@app.route("/dashboard")
def dashboard():
    user = session.get("user")
    return f"This Dashboard is for : {user}"



if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)