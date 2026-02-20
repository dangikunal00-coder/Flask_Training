from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20))
    email = db.Column(db.String(50), unique=True, nullable=False)
    role = db.Column(db.String(20), default="user")
    password = db.Column(db.String(20))
