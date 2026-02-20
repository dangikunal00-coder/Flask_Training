from flask import Flask, request, render_template,flash, redirect, url_for, session
from flask_bcrypt import Bcrypt
from model import db, User, Bookmark

app = Flask(__name__)
bcrypt = Bcrypt(app)

app.config["SECRET_KEY"] = "0187CS231101-secrethai"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

db.init_app(app)

@app.route("/")
def base():
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

        new_user = User(username=username, email=email, password=hashed_pw)

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("base"))

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["username"] = user.username
            flash("Login successful!")
            return redirect(url_for("dashboard"))
        
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    user_bookmarks = Bookmark.query.filter_by(user_id=session["user_id"]).all()

    return render_template("dashboard.html", bookmarks=user_bookmarks)


@app.route("/add", methods=["GET", "POST"])
def add_bookmark():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        title = request.form["title"]
        url = request.form["url"]
        notes = request.form["notes"]

        new_bookmark = Bookmark(
            title=title,
            url=url,
            notes=notes,
            user_id=session["user_id"]
        )

        db.session.add(new_bookmark)
        db.session.commit()

        return redirect(url_for("dashboard"))

    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_bookmark(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    bookmark = Bookmark.query.get_or_404(id)

    if bookmark.user_id != session["user_id"]:
        return "Unauthorized", 403

    if request.method == "POST":
        bookmark.title = request.form["title"]
        bookmark.url = request.form["url"]
        bookmark.notes = request.form["notes"]

        db.session.commit()
        return redirect(url_for("dashboard"))

    return render_template("edit.html", bookmark=bookmark)


@app.route("/delete/<int:id>")
def delete_bookmark(id):
    if "user_id" not in session:
        return redirect(url_for("login"))

    bookmark = Bookmark.query.get_or_404(id)

    if bookmark.user_id != session["user_id"]:
        return "Unauthorized", 403

    db.session.delete(bookmark)
    db.session.commit()

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)