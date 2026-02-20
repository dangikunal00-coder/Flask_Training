# from flask import Flask, jsonify,request
# from flask_sqlalchemy import SQLAlchemy

# app = Flask(__name__)

# inventory = [
#     {
#         'item_id': 0,
#         'item_name': 'Macbook Pro',
#         'price': 1000000
#     },
#     {
#         'item_id': 1,
#         'item_name': 'Macbook Air',
#         'price': 500000
#     },
#     {
#         'item_id': 2,
#         'item_name': 'iPhone 13',
#         'price': 50000
#     },
#     {
#         'item_id': 3,
#         'item_name': 'AirPods',
#         'price': 25000
#     },
#     {
#         'item_id': 4,
#         'item_name': 'iPad',
#         'price': 25000
#     }
# ]


# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"

# db = SQLAlchemy(app)

# class Item(db.Model):
#     item_id = db.Column(db.Integer, primary_key=True)
#     item_name = db.Column(db.String(50), nullable=False)
#     price = db.Column(db.Integer, nullable=False)
    
    
# @app.route('/')
# def index():
#     return "<h1>Inventory</h1>"

# @app.route('/inventory', methods=['GET'])
# def get_inventory():
#     return jsonify(inventory)


# @app.route('/inventory/<int:item_id>', methods=['POST'])
# def get_item(item_id):
#     for item in inventory:  
#         if item['item_id'] == item_id:
#             return jsonify(item)
#     return jsonify({'message': 'Item not found'}), 404


# @app.route('/add_item', methods=['POST'])
# def add_item():

#     new_item = {
#         'item_id': request.json['item_id'],
#         'item_name': request.json['item_name'],
#         'price': request.json['price']
#     }
#     inventory.append(new_item)
#     return jsonify(new_item)

# if __name__ == '__main__':
#     with app.app_context():
#         db.create_all()
        
#     app.run(debug=True) 

























from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# ensure database is created in project folder safely
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "project.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ------------------ DATABASE MODEL ------------------
class Item(db.Model):
    item_id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Integer, nullable=False)

# ------------------ ROUTES ------------------

@app.route('/')
def index():
    return "<h1>Inventory API Running</h1>"

# GET all items
@app.route('/inventory', methods=['GET'])
def get_inventory():
    items = Item.query.all()

    result = []
    for item in items:
        result.append({
            "item_id": item.item_id,
            "item_name": item.item_name,
            "price": item.price
        })

    return jsonify(result)

# GET single item
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = Item.query.get(item_id)

    if not item:
        return jsonify({"message": "Item not found"}), 404

    return jsonify({
        "item_id": item.item_id,
        "item_name": item.item_name,
        "price": item.price
    })

# ADD item
@app.route('/add_item', methods=['POST'])
def add_item():
    data = request.get_json()

    item = Item(
        item_id=data['item_id'],
        item_name=data['item_name'],
        price=data['price']
    )

    db.session.add(item)
    db.session.commit()

    return jsonify({"message": "Item added successfully"})

# ------------------ MAIN ------------------

if __name__ == '__main__':
    with app.app_context():
        db.create_all()   # creates project.db automatically

    app.run(debug=True)
