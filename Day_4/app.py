from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(20))
    role = db.Column(db.String(20))
    email = db.Column(db.String(20), unique = True, nullable = False)
    
    
class Post(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(20))
    content = db.Column(db.Text)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey(User.id),
        nullable = False
    )
    
    
@app.route("/")
def hello_world():
    return "<h1>Hello world</h1>"

@app.route("/add")
def add():
    admin = User(name = "Kunal", role = "Admin", email = "kunaldangi@gmail.com")
    try:
        db.session.add(admin)
        db.session.commit()
        
    except Exception as e:
        db.session.rollback()
        return f"Email already exists {e}"
    return "Data Added "

@app.route("/show")
def show():
    # user = User.query.all()
    # for i in user:
    #     print(i.name, i.role)
        
    user = User.query.filter_by(id="1").first() # aagr primary key k through data cahiye toh .get for rest use filter_by
   
    return f"{user.name}"

# @app.route("/update")
# def update():
#     user = User.query.get(1)
#     user.name = "Monis"
#     us = User.query.get(3)
#     us.name = "Divjot"
#     db.session.commit()
    
#     return "Update hoo gya ....."


# @app.route("/delete")
# def delete():
#     user = User.query.get(4)
#     db.session.delete(user)
#     db.session.commit()
    
#     return "Delete hoo gya ....."


@app.route("/update/<new_name>")
def update(new_name):
    user = User.query.get(1)
    user.name = new_name

    db.session.commit()
    
    return "Update hoo gya ....."

@app.route("/delete/<int:id>")
def delete(id):
    user = User.query.get(id)
    db.session.delete(user)
    db.session.commit()
    
    return "Delete hoo gya ....."

@app.route("/updatemail/<email>")
def update_mail(email):
    user = User.query.get(1)
    user.email = email

    db.session.commit()
    
    return "Update hoo gya ....."

@app.route("/showall")
def show_all():
    #users = User.query.all()
    
    # Using order_by
    users = User.query.order_by(User.id).all()    # if want in descending order then orderby(desc(User.id)).all()
    
    return render_template("index.html", users = users)
# DAY - 5

@app.route("/show_user")
def show_user():
    users = User.query.filter(User.name.like("k%")).all()
    
    return render_template("index.html", users = users)


@app.route("/post/<name>")
def post(name):
    # user = User(name = "kunal", role = "Rolaaa", email = "kunaldangi@gmail.com")
    # db.session.add(user)    
    # db.session.commit()
    # post = Post(
    # title = "New post",
    # content = " Content wala part ....",
    # user_id = user.id)
    # db.session.add(post)
    # db.session.commit()
    # return f"{post.title}, {post.user_id}"
    
    user = User.query.filter_by(name = name).first()
    
    if user:
        post = Post(
            title = "users post",
            content = f"this post is created by  {user.name}",
            user_id = user.id)
        
        db.session.add(post)
        db.session.commit()
        return f"{post.title}, {post.user_id}"
    
    
    return f"NO user found"
    
    
# @app.route("/show_post")
# def show_post():
#     posts = db.session.query(User, Post)\
#         .join(User, Post.user_id == User.id)\
            
#     print(posts)
    
#     for user, post in posts:
#         print(f"{post.title} by {user.name}")
        
#     return f"{posts}"

@app.route("/show_post")
def show_post():
    page = request.args.get('page', 1, type=int)
    posts = db.session.query(User, Post)\
        .join(User, Post.user_id == User.id)\
            .pagination(
                page = page
            )
            
            
    print(posts)
    
    for user, post in posts:
        print(f"{post.title} by {user.name}")
        
    return f"{posts}"

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)