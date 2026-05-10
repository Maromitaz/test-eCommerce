from flask import Flask, json
from .routes.subscriptions import *

app = Flask(__name__)

@app.route("/v1/subscriptions", methods=["POST"])
def create_subscription():
    data = {
        "test":"test"
    }
    response = app.response_class(
        response=json.dumps(data),
        status=200,
        mimetype='application/json'
    )
    return response

@app.route("/v1/subscriptions/<int:id>", methods=["GET"])
def check_subscription(id):
    data = {
        "test":f"{id}"
    }
    response = app.response_class(
        response=json.dumps(data),
        status=200,
        mimetype='application/json'
    )
    return response

@app.route("/v1/subscriptions/<int:id>/cancel", methods=["POST"])
def cancel_subscription(id):
    data = {
        "test":f"{id}"
    }
    response = app.response_class(
        response=json.dumps(data),
        status=200,
        mimetype='application/json'
    )
    return response

@app.route("/v1/webhooks/billing", methods=["GET"])
def get_billing_event():
    data = {
        "test":"test"
    }
    response = app.response_class(
        response=json.dumps(data),
        status=200,
        mimetype='application/json'
    )
    return response

@app.route("/v1/subscriptions/<int:id>/cancel", methods=["POST"])
def cancel_subscription(id):
    data = {
        "test":f"{id}"
    }
    response = app.response_class(
        response=json.dumps(data),
        status=200,
        mimetype='application/json'
    )
    return response

if __name__ == "__main__":
    app.run(
        host="0.0.0.0", 
        port=5000,
        # debug=True
        )
