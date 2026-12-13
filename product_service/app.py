from flask import Flask, jsonify

app = Flask(__name__)

products = [{"id": 1, "name": "Laptop", "price": 900},
            {"id": 2, "name": "Mouse", "price": 22},]

@app.route("/products")
def get_products():
    return jsonify(products)

app.run(host="0.0.0.0", port=5001)