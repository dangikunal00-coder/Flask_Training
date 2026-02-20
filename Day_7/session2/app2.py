from flask import Flask, render_template, request, session, url_for, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
app.app_key = "monis_mera_bhai"

db = SQLAlchemy(app)

class Users(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20))
    email = db.Column(db.String(20), unique = True, nullable = False)
    role = db.Column(db.String(20), default = "user")
    password = db.Column(db.String(20))
    

def admin_required(func):
    @wraps(func)
    def wrapper(*args, *kwargs):
        if session.get("role")!="admin":
            return "You are not allowed"
        else:
            return func(*args, *kwargs)
        
    return wrapper
    

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_user", method =["POST", "GET"])
def add_user():
    if request.method == "POST":
        user = request.form.get("name")
        email = request.form.get("email")
        role = request.form.get("role")
        password = request.form.get("password")
        
        try:
            db.session.add(user)
            db.session.commit()
            
        except Exception:
            return f"Account with this {email} already exist"
        
        return render_template(url_for(home))
        
    return render_template("base.html")

@app.route("/add_admin")
def add_admin():
    name="Admin"
    email="admin@gmail.com"
    role="admin"
    password="1234567"
    user = Users(name=name, email=email, role=role, password=password)
    db.session.add(user)
    db.session.commit()
    return f"Admin created with mail {email} and {password}"

@app.route("/login", method =["POST", "GET"])
def login():
    if request.method == "POST":
        user = request.form.get("name")
        session["user"] = user
        return redirect (url_for("user"))
    return render_template ("login.html")


@app.route("/task")
def task():
    return "task page"

@app.route("/users")
def users():
    return "users page"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)