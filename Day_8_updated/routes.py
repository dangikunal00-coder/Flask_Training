from flask import render_template, request, url_for, redirect
from database import db, Users

def register_routes(app):

    @app.route("/")
    def home():
        return render_template("home.html")

    @app.route("/signup")
    def signup():
        return render_template("signup.html")

    @app.route("/login")
    def login():
        return render_template("login.html")

    @app.route("/dashboard")
    def dashboard():
        return render_template("dashboard.html")

    @app.route("/add_admin")
    def add_admin():
        name = "Admin"
        email = "admin@gmail.com"
        role = "admin"
        password = "1234567"
        user = Users(name=name, email=email, role=role, password=password)
        db.session.add(user)
        db.session.commit()
        return f"Admin created with mail {email} and {password}"

    @app.route("/register", methods=["POST", "GET"])
    def register():
        if request.method == "POST":
            name = request.form.get("name")
            password = request.form.get("password")
            email = request.form.get("email")

            try:
                user = Users(name=name, password=password, email=email)
                db.session.add(user)
                db.session.commit()
                return redirect(url_for("login"))
            except Exception as e:
                db.session.rollback()
                print(f"Unable to add the user: {e}")
                return redirect(url_for("signup"))

        return render_template("signup.html")

    @app.route("/logIn", methods=["POST", "GET"])
    def logIn():
        if request.method == "POST":
            password = request.form.get("password")
            email = request.form.get("email")

            try:
                user = Users.query.filter_by(email=email).first()
                if user and user.password == password:
                    return render_template("dashboard.html")
                else:
                    return redirect(url_for("login"))
            except:
                return redirect(url_for("login"))

        return render_template("login.html")

    @app.route("/db")
    def database():
        user = Users.query.all()
        return render_template("db.html", user=user)