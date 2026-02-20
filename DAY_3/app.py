from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("webpage.html")

@app.route("/show/<name>/<int:age>")
def show_function_dl(name, age):
    return render_template("about.html", name = name, age = age)

@app.route("/access/<role>")
def show_function_role(role):
    return render_template("page.html", role = role)

if __name__ == "__main__":
    app.run(debug=True)