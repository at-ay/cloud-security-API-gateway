"""
User Service
Provides user profile management endpoints.
DO NOT MODIFY - This is provided as part of the project infrastructure.

NOTE: This service has NO security. It trusts the API gateway
to enforce authentication and authorization before requests arrive here.
"""

from flask import Flask, request, jsonify

app = Flask(__name__)

# Mock user data
USERS = {
    "1": {
        "id": "1",
        "username": "admin",
        "email": "admin@example.com",
        "role": "admin",
        "created_at": "2024-01-15T10:00:00Z"
    },
    "123": {
        "id": "123",
        "username": "alice",
        "email": "alice@example.com",
        "role": "user",
        "created_at": "2024-03-20T14:30:00Z"
    },
    "456": {
        "id": "456",
        "username": "bob",
        "email": "bob@example.com",
        "role": "user",
        "created_at": "2024-05-10T09:15:00Z"
    },
    "999": {
        "id": "999",
        "username": "guest",
        "email": "guest@example.com",
        "role": "guest",
        "created_at": "2024-06-01T12:00:00Z"
    }
}


@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get user profile by ID."""
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    """Update user profile."""
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json() or {}
    return jsonify({
        "message": "User updated successfully",
        "id": user_id,
        "updated_fields": list(data.keys())
    })


@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete user (admin only - enforced by gateway)."""
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify({
        "message": "User deleted successfully",
        "id": user_id
    })


@app.route('/admin/users', methods=['GET'])
def list_all_users():
    """List all users (admin only - enforced by gateway)."""
    return jsonify({
        "users": list(USERS.values()),
        "total": len(USERS)
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "user-service"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8002, debug=False)
