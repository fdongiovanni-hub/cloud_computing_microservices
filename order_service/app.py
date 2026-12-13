from flask import Flask, jsonify, request
import requests, os #to send requests to other services

PRODUCT_SERVICE_URL = os.environ.get("PRODUCT_SERVICE_URL", "http://localhost:5001")
app = Flask(__name__)

@app.route("/orders", methods=["POST"])
def order_products():
    order_list = request.get_json() #transform the request in python dictionary
    print(f"ordered items: {order_list}")

    if not isinstance(order_list, list): 
        return jsonify({"error": "order is not a list"}), 400
    
    for order in order_list:
            if "id" not in order or "quantity" not in order:
                return jsonify({"error": "field not found"}), 400
            if order["quantity"] <= 0:
                return jsonify({"error": f"{order['quantity']} is an invalid amount"}), 400
           
    #performs get request to product_service
    try:
        products = requests.get(PRODUCT_SERVICE_URL + "/products", timeout=3).json()
    except requests.exceptions.RequestException:
        return jsonify({"error": "product service not reachable"}), 503

    print(f"full products catalogue: {products}")

    #for cycle to search for available items
    available = []
    found = None
    total = 0
    for order in order_list:
        for item in products:
            if item["id"] == order["id"]:
                found = item
        if found == None: return jsonify({"error": f"order {order['id']} not found"}), 404
        else:
            #subtotal of order
            subtotal = order["quantity"] * found["price"]
            total += subtotal
            available.append({"name": found["name"], "price": found["price"], "quantity": order["quantity"], "subtotal": subtotal})
            found = None
    
    return jsonify({"available": available, "total": total})

app.run(host="0.0.0.0", port=5002)