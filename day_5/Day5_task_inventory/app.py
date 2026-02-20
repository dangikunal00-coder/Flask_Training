from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventory.db"

db = SQLAlchemy(app)

class Shop(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    product_name = db.Column(db.String(20))
    price = db.Column(db.Integer)
    quantity = db.Column(db.Integer)
    details = db.Column(db.String(200))
   
    
@app.route("/")
def hello_world():
    return "<h1>Hello world</h1>"

@app.route("/add")
def add():
    product = Shop(product_name = "lamp", price = 200, quantity = 5, details = "Bahut he aacha lamp hai ....")
    db.session.add(product)
    db.session.commit()
    
    return "<h1>Hoo gya product add ....</h1>"

@app.route("/update/<new_name>")
def update(new_name):
    pro = Shop.query.get(1)
    pro.product_name = new_name

    db.session.commit()
    
    return "Update hoo gya ....."


@app.route("/add_product/<pro_name>&<int:p>&<int:q>&<detail>")
def add_product(pro_name, p, q, detail):
    product = Shop(product_name = pro_name, price = p, quantity = q, details = detail)
    db.session.add(product)
    db.session.commit()
    
    return "<h1>Hoo gya product add ....</h1>"

@app.route("/show")
def show():
    pro = Shop.query.all()
    return render_template("inventory.html", pro = pro)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        
    app.run(debug=True)