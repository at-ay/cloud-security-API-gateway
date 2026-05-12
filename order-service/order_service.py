"""
Order Service
Provides order management endpoints.
DO NOT MODIFY - This is provided as part of the project infrastructure.

NOTE: This service has NO security. It trusts the API gateway
to enforce authentication and authorization before requests arrive here.
"""

from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Mock order data
ORDERS = {
    "order_1001": {
        "id": "order_1001",
        "user_id": "123",
        "items": [
            {"product_id": "1", "name": "Widget", "quantity": 2, "price": 29.99},
            {"product_id": "3", "name": "Doohickey", "quantity": 1, "price": 19.99}
        ],
        "total": 79.97,
        "status": "pending",
        "created_at": "2024-11-01T10:30:00Z"
    },
    "order_1002": {
        "id": "order_1002",
        "user_id": "123",
        "items": [
            {"product_id": "2", "name": "Gadget", "quantity": 1, "price": 49.99}
        ],
        "total": 49.99,
        "status": "shipped",
        "created_at": "2024-11-05T14:20:00Z"
    },
    "order_1003": {
        "id": "order_1003",
        "user_id": "456",
        "items": [
            {"product_id": "1", "name": "Widget", "quantity": 5, "price": 29.99}
        ],
        "total": 149.95,
        "status": "delivered",
        "created_at": "2024-10-15T09:00:00Z"
    }
}


@app.route('/orders', methods=['GET'])
def list_orders():
    """List orders. Gateway should filter by user context."""
    return jsonify({
        "orders": list(ORDERS.values()),
        "total": len(ORDERS)
    })


@app.route('/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    """Get specific order by ID."""
    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order)


@app.route('/orders', methods=['POST'])
def create_order():
    """Create a new order."""
    data = request.get_json() or {}
    new_order = {
        "id": f"order_{len(ORDERS) + 1004}",
        "user_id": data.get("user_id", "unknown"),
        "items": data.get("items", []),
        "total": data.get("total", 0),
        "status": "pending",
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    return jsonify({
        "message": "Order created successfully",
        "order": new_order
    }), 201


@app.route('/orders/<order_id>', methods=['DELETE'])
def delete_order(order_id):
    """Delete order (admin only - enforced by gateway)."""
    order = ORDERS.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404

    return jsonify({
        "message": "Order deleted successfully",
        "id": order_id
    })


@app.route('/admin/orders', methods=['GET'])
def list_all_orders():
    """List all orders across all users (admin only - enforced by gateway)."""
    return jsonify({
        "orders": list(ORDERS.values()),
        "total": len(ORDERS),
        "note": "All orders across all users"
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "order-service"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8003, debug=False)
