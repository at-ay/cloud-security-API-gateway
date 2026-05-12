#!/usr/bin/env python3
"""
Token Generator
Generates pre-signed JWT tokens for testing the API gateway.
Run this script to regenerate test-tokens.sh if needed.

Usage:
    python generate-tokens.py
"""

import jwt
from datetime import datetime, timedelta

SECRET_KEY = "test-secret-key-do-not-use-in-production"


def generate_token(user_id, username, role, expires_in_days=365*5):
    """Generate a valid JWT token."""
    payload = {
        'user_id': user_id,
        'username': username,
        'role': role,
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(days=expires_in_days)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')


def generate_expired_token(user_id, username, role):
    """Generate an expired JWT token for testing."""
    payload = {
        'user_id': user_id,
        'username': username,
        'role': role,
        'iat': datetime(2020, 1, 1),
        'exp': datetime(2020, 1, 2)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')


def generate_invalid_signature_token(user_id, username, role):
    """Generate a token signed with wrong key."""
    payload = {
        'user_id': user_id,
        'username': username,
        'role': role,
        'iat': datetime.utcnow(),
        'exp': datetime.utcnow() + timedelta(days=365)
    }
    return jwt.encode(payload, "wrong-secret-key", algorithm='HS256')


def main():
    tokens = {
        # Valid tokens (long expiration)
        'ADMIN_TOKEN': generate_token('1', 'admin', 'admin'),
        'USER_123_TOKEN': generate_token('123', 'alice', 'user'),
        'USER_456_TOKEN': generate_token('456', 'bob', 'user'),
        'GUEST_TOKEN': generate_token('999', 'guest', 'guest'),

        # Invalid tokens (for testing error handling)
        'EXPIRED_TOKEN': generate_expired_token('123', 'alice', 'user'),
        'INVALID_SIGNATURE_TOKEN': generate_invalid_signature_token('123', 'alice', 'user'),
    }

    # Write test-tokens.sh
    with open('test-tokens.sh', 'w') as f:
        f.write('#!/bin/bash\n')
        f.write('# Pre-generated JWT tokens for testing\n')
        f.write('# Source this file: source test-tokens.sh\n')
        f.write(f'# Generated: {datetime.utcnow().isoformat()}Z\n')
        f.write(f'# Secret: {SECRET_KEY}\n')
        f.write('#\n')
        f.write('# Valid tokens expire in 5 years.\n')
        f.write('# To regenerate: python generate-tokens.py\n\n')

        f.write('# ============ Valid Tokens ============\n\n')

        f.write('# Admin user (role: admin, user_id: 1)\n')
        f.write(f'export ADMIN_TOKEN="{tokens["ADMIN_TOKEN"]}"\n\n')

        f.write('# Regular user Alice (role: user, user_id: 123)\n')
        f.write(f'export USER_123_TOKEN="{tokens["USER_123_TOKEN"]}"\n\n')

        f.write('# Regular user Bob (role: user, user_id: 456)\n')
        f.write(f'export USER_456_TOKEN="{tokens["USER_456_TOKEN"]}"\n\n')

        f.write('# Guest user (role: guest, user_id: 999)\n')
        f.write(f'export GUEST_TOKEN="{tokens["GUEST_TOKEN"]}"\n\n')

        f.write('# ============ Invalid Tokens (for testing) ============\n\n')

        f.write('# Expired token (expired in January 2020)\n')
        f.write(f'export EXPIRED_TOKEN="{tokens["EXPIRED_TOKEN"]}"\n\n')

        f.write('# Token signed with wrong secret key\n')
        f.write(f'export INVALID_SIGNATURE_TOKEN="{tokens["INVALID_SIGNATURE_TOKEN"]}"\n\n')

        f.write('# Malformed token (not valid JWT format)\n')
        f.write('export MALFORMED_TOKEN="this.is.not.a.valid.jwt.token"\n\n')

        f.write('# Token with no expiration claim (missing exp field)\n')
        no_exp_payload = {'user_id': '123', 'username': 'alice', 'role': 'user'}
        no_exp_token = jwt.encode(no_exp_payload, SECRET_KEY, algorithm='HS256')
        f.write(f'export NO_EXPIRY_TOKEN="{no_exp_token}"\n\n')

        f.write('echo "Test tokens loaded successfully!"\n')
        f.write('echo "Valid tokens: ADMIN_TOKEN, USER_123_TOKEN, USER_456_TOKEN, GUEST_TOKEN"\n')
        f.write('echo "Invalid tokens: EXPIRED_TOKEN, INVALID_SIGNATURE_TOKEN, MALFORMED_TOKEN, NO_EXPIRY_TOKEN"\n')

    print("Generated test-tokens.sh")
    print()
    print("Tokens generated:")
    for name, token in tokens.items():
        try:
            decoded = jwt.decode(token, SECRET_KEY, algorithms=['HS256'],
                                 options={"verify_exp": False})
            print(f"  {name}: role={decoded.get('role')}, user_id={decoded.get('user_id')}")
        except jwt.InvalidSignatureError:
            print(f"  {name}: (signed with wrong key - for testing)")
        except Exception as e:
            print(f"  {name}: (invalid - {e})")


if __name__ == '__main__':
    main()
