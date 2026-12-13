from flask import Flask, jsonify, request
import requests, os #to send requests to other services

app = Flask(__name__)

@app.route("/orders", methods=["POST"])
def order_products():
    order_list = request.get_json() #transform the request in python dictionary
    print(f"ordered items: {order_list}")

    #performs get request to product_service
    products = requests.get("http://localhost:5001/products").json()
    print(f"full products catalogue: {products}")

    #for cycle to search for available items
    available = []
    found = None
    total = 0
    for order in order_list:
        if "id" not in order or "quantity" not in order:
            return jsonify({"error": "field not found"}), 404
        if order["quantity"] <= 0:
            return jsonify({"error": f"{order["quantity"]} is an invalid amount"}), 404
        for item in products:
            if item["id"] == order["id"]:
                found = item
        if found == None: return jsonify({"error": f"order {order["id"]} not found"}), 404
        else:
            #subtotal of order
            subtotal = order["quantity"] * found["price"]
            total += subtotal
            available.append({"name": found["name"], "price": found["price"], "quantity": order["quantity"], "subtotal": subtotal})
            found = None
    
    return jsonify({"available": available, "total": total})

app.run(host="0.0.0.0", port=5002)