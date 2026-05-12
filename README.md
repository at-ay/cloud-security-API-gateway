# API Security Gateway Project - Starter Materials

## Overview

This repository contains the backend services and supporting materials for the API Security Gateway project. Your task is to implement the **API Gateway** that sits in front of these services and enforces security controls.

## Architecture

```
Client Requests
      │
      ▼
┌─────────────────────────┐
│   API Gateway (:8000)   │  ← YOU IMPLEMENT THIS
│   - JWT Validation      │
│   - RBAC Authorization  │
│   - Rate Limiting       │
│   - Input Validation    │
│   - Security Logging    │
└────────┬────────────────┘
         │ (internal network)
         │
    ┌────┼──────────┬──────────────┐
    │    │          │              │
    ▼    ▼          ▼              ▼
 Auth  User      Order        Product
 :8001 :8002     :8003        :8004
```

## Prerequisites

- Docker and Docker Compose
- Python 3.9+ (for token generation script)
- curl or Postman (for manual testing)

## Quick Start

### 1. Start Backend Services

```bash
docker-compose up --build
```

This starts all four backend services:

| Service         | Port | Description                    |
|-----------------|------|--------------------------------|
| Auth Service    | 8001 | Login and JWT token generation |
| User Service    | 8002 | User profile management        |
| Order Service   | 8003 | Order management               |
| Product Service | 8004 | Product catalog (public)       |

### 2. Verify Services Are Running

```bash
# Test auth service
curl -X POST http://localhost:8001/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@example.com", "password": "admin123"}'

# Test user service
curl http://localhost:8002/users/1

# Test product service
curl http://localhost:8004/products
```

### 3. Load Test Tokens

```bash
source test-tokens.sh
echo $ADMIN_TOKEN
```

### 4. Implement Your Gateway

Your gateway implementation goes in the `gateway/` directory. See `gateway/README.md` for requirements.

## JWT Configuration

**Algorithm:** HS256 (symmetric)
**Secret Key:** `test-secret-key-do-not-use-in-production`

This secret key is shared between the auth service (which creates tokens) and your gateway (which validates them).

**Production Note:** Real systems typically use RS256 (asymmetric) signing where the auth service holds a private key and the gateway only has the public key. This prevents a compromised gateway from forging tokens. We use HS256 here for simplicity.

## Test Users

| Email               | Password  | Role  | User ID |
|---------------------|-----------|-------|---------|
| admin@example.com   | admin123  | admin | 1       |
| alice@example.com   | alice123  | user  | 123     |
| bob@example.com     | bob123    | user  | 456     |
| guest@example.com   | guest123  | guest | 999     |

## Project Files

```
api-gateway-project/
├── README.md                    # This file
├── docker-compose.yml           # Start all backend services
├── openapi-spec.yaml            # Complete API specification
├── authorization-matrix.md      # Permissions per endpoint/role
├── example-requests.md          # Sample curl commands
├── test-tokens.sh               # Pre-generated JWT tokens
├── generate-tokens.py           # Regenerate tokens if needed
│
├── auth-service/                # Authentication service (provided)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── auth_service.py
│
├── user-service/                # User management service (provided)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── user_service.py
│
├── order-service/               # Order management service (provided)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── order_service.py
│
├── product-service/             # Product catalog service (provided)
│   ├── Dockerfile
│   ├── requirements.txt
│   └── product_service.py
│
└── gateway/                     # YOUR IMPLEMENTATION
    └── README.md
```

## Important Notes

- **Do not modify** the provided backend services
- Your gateway should listen on port **8000**
- All backend services have **no security** - they trust the gateway to enforce access control
- The backend services return mock data - no database is involved
- See `authorization-matrix.md` for the complete permission requirements
