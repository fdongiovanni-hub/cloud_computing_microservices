
from flask import Flask, jsonify, request
import requests, os #to send requests to other services

PRODUCT_SERVICE_URL = os.environ.get("PRODUCT_SERVICE_URL", "http://localhost:5001")
ORDER_SERVICE_URL = os.environ.get("ORDER_SERVICE_URL", "http://localhost:5002")

app = Flask(__name__)

@app.route("/products")
def get_products():
    try:
        r = requests.get(PRODUCT_SERVICE_URL + "/products", timeout=3)
    except requests.exceptions.RequestException:
        return jsonify({"error": "product service not reachable"}), 503

    return jsonify(r.json()), r.status_code



@app.route("/orders", methods=["POST"])
def order_products():
    order_list = request.get_json()

    try:
        r = requests.post(ORDER_SERVICE_URL + "/orders", json=order_list, timeout=3)
    except requests.exceptions.RequestException:
        return jsonify({"error": "order service not reachable"}), 503

    print(f"full products catalogue: {r}")

    
    return jsonify(r.json()), r.status_code

app.run(host="0.0.0.0", port=5000)