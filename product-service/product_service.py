"""
Product Service
Provides product catalog endpoints.
DO NOT MODIFY - This is provided as part of the project infrastructure.

NOTE: This service has NO security. It trusts the API gateway
to enforce authentication and authorization before requests arrive here.
GET endpoints are public (accessible by everyone including guests).
POST/PUT/DELETE endpoints are admin-only (enforced by gateway).
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# Mock product data
PRODUCTS = [
    {
        "id": "1",
        "name": "Widget",
        "description": "A standard widget for everyday use",
        "price": 29.99,
        "category": "tools",
        "stock": 100
    },
    {
        "id": "2",
        "name": "Gadget",
        "description": "An advanced gadget with multiple features",
        "price": 49.99,
        "category": "electronics",
        "stock": 50
    },
    {
        "id": "3",
        "name": "Doohickey",
        "description": "A compact doohickey for small tasks",
        "price": 19.99,
        "category": "tools",
        "stock": 200
    },
    {
        "id": "4",
        "name": "Thingamajig",
        "description": "A versatile thingamajig for professionals",
        "price": 89.99,
        "category": "electronics",
        "stock": 25
    },
    {
        "id": "5",
        "name": "Whatchamacallit",
        "description": "The original whatchamacallit since 1999",
        "price": 14.99,
        "category": "accessories",
        "stock": 500
    }
]


@app.route('/products', methods=['GET'])
def list_products():
    """List all products (public - no auth required)."""
    return jsonify({
        "products": PRODUCTS,
        "total": len(PRODUCTS)
    })


@app.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get specific product by ID (public - no auth required)."""
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)


@app.route('/products', methods=['POST'])
def create_product():
    """Create a new product (admin only - enforced by gateway)."""
    data = request.get_json() or {}
    new_product = {
        "id": str(len(PRODUCTS) + 1),
        "name": data.get("name", "New Product"),
        "description": data.get("description", ""),
        "price": data.get("price", 0),
        "category": data.get("category", "uncategorized"),
        "stock": data.get("stock", 0)
    }
    return jsonify({
        "message": "Product created successfully",
        "product": new_product
    }), 201


@app.route('/products/<product_id>', methods=['PUT'])
def update_product(product_id):
    """Update a product (admin only - enforced by gateway)."""
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    data = request.get_json() or {}
    return jsonify({
        "message": "Product updated successfully",
        "id": product_id,
        "updated_fields": list(data.keys())
    })


@app.route('/products/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Delete a product (admin only - enforced by gateway)."""
    product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({
        "message": "Product deleted successfully",
        "id": product_id
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "product-service"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8004, debug=False)
