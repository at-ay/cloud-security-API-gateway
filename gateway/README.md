# Gateway - Your Implementation

This directory is where you implement your API Security Gateway.

## Requirements

Your gateway must:

1. **Listen on port 8000**
2. **Route requests** to the correct backend service
3. **Enforce the authorization matrix** defined in `../authorization-matrix.md`
4. **Implement all security features** described in the project assignment

## Backend Service URLs

When running via Docker Compose, backend services are available at:

| Service         | URL                          |
|-----------------|------------------------------|
| Auth Service    | `http://auth-service:8001`   |
| User Service    | `http://user-service:8002`   |
| Order Service   | `http://order-service:8003`  |
| Product Service | `http://product-service:8004`|

When running locally (without Docker networking):

| Service         | URL                       |
|-----------------|---------------------------|
| Auth Service    | `http://localhost:8001`    |
| User Service    | `http://localhost:8002`    |
| Order Service   | `http://localhost:8003`    |
| Product Service | `http://localhost:8004`    |

## JWT Configuration

- **Algorithm:** HS256
- **Secret Key:** `test-secret-key-do-not-use-in-production`
- **Claims in token:** `user_id`, `username`, `role`, `iat`, `exp`

## Suggested File Structure

```
gateway/
├── Dockerfile
├── requirements.txt
├── gateway.py              # Main application entry point
├── config.py               # Configuration (routes, JWT secret, etc.)
├── middleware/
│   ├── auth.py             # JWT validation middleware
│   ├── authorization.py    # RBAC middleware
│   ├── rate_limiter.py     # Rate limiting middleware
│   ├── input_validator.py  # Input validation middleware
│   └── logger.py           # Security logging middleware
└── tests/
    ├── test_auth.py         # Authentication tests
    ├── test_authz.py        # Authorization tests
    ├── test_rate_limit.py   # Rate limiting tests
    ├── test_injection.py    # Injection prevention tests
    └── test_load.py         # Load tests
```

This is a suggestion. You may organize your code however you prefer.

## Quick Test

After implementing your gateway, load the test tokens and verify:

```bash
source ../test-tokens.sh

# Should succeed (admin accessing admin endpoint)
curl http://localhost:8000/api/admin/users \
  -H "Authorization: Bearer $ADMIN_TOKEN"

# Should fail with 403 (user accessing admin endpoint)
curl http://localhost:8000/api/admin/users \
  -H "Authorization: Bearer $USER_123_TOKEN"

# Should fail with 401 (no token)
curl http://localhost:8000/api/admin/users
```
