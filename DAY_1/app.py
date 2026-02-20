from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'

db = SQLAlchemy(app)

class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    def __repr__(self):
        return f"{self.sno} - {self.title}"

@app.route("/")
def hello_world():
    todolist = Todo.query.all()
    return render_template("index.html", todolist=todolist)

@app.route("/show_todo")
def show_function_todo():
    todo = Todo(
        title="Virat Kohli",
        description="Number 1 batsman in the world !!"
    )
    db.session.add(todo)
    db.session.commit()
    return "Todo added successfully!"
    

@app.route("/show/<name>/<age>")
def show_function(name, age):
    return render_template("about.html", name = name, age = age)

# Practical 1

@app.route("/welcome/<name>")
def show_function_wel_name(name):
    return render_template("about.html", name = name)


if __name__ == "__main__":
    app.run(debug=True)
