"""
Authentication Service
Handles user login and JWT token generation.
DO NOT MODIFY - This is provided as part of the project infrastructure.
"""

from flask import Flask, request, jsonify
import jwt
import bcrypt
import os
from datetime import datetime, timedelta

app = Flask(__name__)

SECRET_KEY = os.environ.get('JWT_SECRET', 'test-secret-key-do-not-use-in-production')

# Pre-configured test users
# Passwords are hashed with bcrypt
USERS = {}

def init_users():
    """Initialize users with hashed passwords."""
    global USERS
    USERS = {
        "admin@example.com": {
            "password_hash": bcrypt.hashpw(b"admin123", bcrypt.gensalt()),
            "user_id": "1",
            "username": "admin",
            "role": "admin"
        },
        "alice@example.com": {
            "password_hash": bcrypt.hashpw(b"alice123", bcrypt.gensalt()),
            "user_id": "123",
            "username": "alice",
            "role": "user"
        },
        "bob@example.com": {
            "password_hash": bcrypt.hashpw(b"bob123", bcrypt.gensalt()),
            "user_id": "456",
            "username": "bob",
            "role": "user"
        },
        "guest@example.com": {
            "password_hash": bcrypt.hashpw(b"guest123", bcrypt.gensalt()),
            "user_id": "999",
            "username": "guest",
            "role": "guest"
        }
    }

init_users()


@app.route('/auth/login', methods=['POST'])
def login():
    """
    Authenticate user and return JWT token.

    Request Body:
        {
            "email": "admin@example.com",
            "password": "admin123"
        }

    Response (200):
        {
            "token": "eyJhbGciOi...",
            "user": {
                "id": "1",
                "username": "admin",
                "role": "admin"
            }
        }

    Response (401):
        {"error": "Invalid credentials"}
    """
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body is required"}), 400

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = USERS.get(email)
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if not bcrypt.checkpw(password.encode('utf-8'), user['password_hash']):
        return jsonify({"error": "Invalid credentials"}), 401

    # Generate JWT token
    payload = {
        'user_id': user['user_id'],
        'username': user['username'],
        'role': user['role'],
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(hours=24)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')

    return jsonify({
        'token': token,
        'user': {
            'id': user['user_id'],
            'username': user['username'],
            'role': user['role']
        }
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "service": "auth-service"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001, debug=False)
