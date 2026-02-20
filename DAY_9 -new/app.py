from flask import Flask, jsonify,request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
db = SQLAlchemy(app)

class User(db.Model):
    item_id  = db.Column(db.Integer, primary_key = True)
    item_name = db.Column(db.String(30))
    price = db.Column(db.Integer)
    


inventory = [
    {
        'item_id': 0,
        'item_name': 'Macbook Pro',
        'price': 1000000
    },
    {
        'item_id': 1,
        'item_name': 'Macbook Air',
        'price': 500000
    },
    {
        'item_id': 2,
        'item_name': 'iPhone 13',
        'price': 50000
    },
    {
        'item_id': 3,
        'item_name': 'AirPods',
        'price': 25000
    },
    {
        "item_id": 4,
        "item_name": "iPad",
        "price": 25000
    }
]

@app.route('/')
def index():
    return "<h1>Inventory</h1>"




@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory)

# Add item
@app.route('/add_item', methods=['POST'])
def add_item():
    try:        
        data = request.json
        new_item = User(
            item_name=data['item_name'],
            price=data['price']
        )
        
        db.session.add(new_item)
        db.session.commit()
        return jsonify({"result": "data added successfully"})
        
    except Exception as e:
        print(f"Error code : {e}")
        
        return 404


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug = True)