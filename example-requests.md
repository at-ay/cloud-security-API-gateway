# Example Requests and Responses

This document shows sample API calls and their expected responses. Use these to verify your gateway is working correctly.

Before running these examples, load the test tokens:
```bash
source test-tokens.sh
```

## 1. Authentication

### Login (Public - No JWT Required)

```bash
# Successful login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "password": "alice123"}'
```

**Expected Response (200):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "123",
    "username": "alice",
    "role": "user"
  }
}
```

```bash
# Failed login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "alice@example.com", "password": "wrongpassword"}'
```

**Expected Response (401):**
```json
{
  "error": "Invalid credentials"
}
```

---

## 2. Products (Public Endpoints)

### List Products (No Auth Required)

```bash
curl http://localhost:8000/api/products
```

**Expected Response (200):**
```json
{
  "products": [
    {"id": "1", "name": "Widget", "price": 29.99, ...},
    {"id": "2", "name": "Gadget", "price": 49.99, ...},
    ...
  ],
  "total": 5
}
```

### Get Specific Product (No Auth Required)

```bash
curl http://localhost:8000/api/products/1
```

**Expected Response (200):**
```json
{
  "id": "1",
  "name": "Widget",
  "description": "A standard widget for everyday use",
  "price": 29.99,
  "category": "tools",
  "stock": 100
}
```

### Create Product (Admin Only)

```bash
# As admin - should succeed
curl -X POST http://localhost:8000/api/products \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "New Product", "price": 39.99}'
```

**Expected Response (201):**
```json
{
  "message": "Product created successfully",
  "product": {"id": "6", "name": "New Product", "price": 39.99, ...}
}
```

```bash
# As regular user - should be blocked by gateway
curl -X POST http://localhost:8000/api/products \
  -H "Authorization: Bearer $USER_123_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "New Product", "price": 39.99}'
```

**Expected Response (403):**
```json
{
  "error": "Forbidden"
}
```

---

## 3. Users (Protected Endpoints)

### Get Own Profile (User Accessing Own Data)

```bash
# Alice (user_id: 123) accessing her own profile
curl http://localhost:8000/api/users/123 \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (200):**
```json
{
  "id": "123",
  "username": "alice",
  "email": "alice@example.com",
  "role": "user",
  "created_at": "2024-03-20T14:30:00Z"
}
```

### Access Another User's Profile (Should Be Blocked)

```bash
# Alice (user_id: 123) trying to access Bob's profile (user_id: 456)
curl http://localhost:8000/api/users/456 \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (403):**
```json
{
  "error": "Forbidden"
}
```

### Admin Accessing Any User's Profile

```bash
# Admin accessing Bob's profile
curl http://localhost:8000/api/users/456 \
  -H "Authorization: Bearer $ADMIN_TOKEN"
```

**Expected Response (200):**
```json
{
  "id": "456",
  "username": "bob",
  ...
}
```

### Delete User (Admin Only)

```bash
# Regular user trying to delete - should be blocked
curl -X DELETE http://localhost:8000/api/users/456 \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (403):**
```json
{
  "error": "Forbidden"
}
```

```bash
# Admin deleting user - should succeed
curl -X DELETE http://localhost:8000/api/users/456 \
  -H "Authorization: Bearer $ADMIN_TOKEN"
```

**Expected Response (200):**
```json
{
  "message": "User deleted successfully",
  "id": "456"
}
```

---

## 4. Orders (Protected Endpoints)

### List Orders

```bash
# Authenticated user listing orders
curl http://localhost:8000/api/orders \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (200):**
```json
{
  "orders": [...],
  "total": 3
}
```

### Create Order

```bash
# Authenticated user creating an order
curl -X POST http://localhost:8000/api/orders \
  -H "Authorization: Bearer $USER_123_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items": [{"product_id": "1", "quantity": 2}], "total": 59.98}'
```

**Expected Response (201):**
```json
{
  "message": "Order created successfully",
  "order": {...}
}
```

### Delete Order (Admin Only)

```bash
# Regular user trying to delete - should be blocked
curl -X DELETE http://localhost:8000/api/orders/order_1001 \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (403):**
```json
{
  "error": "Forbidden"
}
```

---

## 5. Admin Endpoints

### List All Users (Admin Only)

```bash
# Admin listing all users
curl http://localhost:8000/api/admin/users \
  -H "Authorization: Bearer $ADMIN_TOKEN"
```

**Expected Response (200):**
```json
{
  "users": [
    {"id": "1", "username": "admin", ...},
    {"id": "123", "username": "alice", ...},
    {"id": "456", "username": "bob", ...},
    {"id": "999", "username": "guest", ...}
  ],
  "total": 4
}
```

```bash
# Regular user trying admin endpoint - should be blocked
curl http://localhost:8000/api/admin/users \
  -H "Authorization: Bearer $USER_123_TOKEN"
```

**Expected Response (403):**
```json
{
  "error": "Forbidden"
}
```

---

## 6. Security Feature Tests

### No Authentication Token

```bash
curl http://localhost:8000/api/users/123
```

**Expected Response (401):**
```json
{
  "error": "Unauthorized"
}
```

### Expired Token

```bash
curl http://localhost:8000/api/users/123 \
  -H "Authorization: Bearer $EXPIRED_TOKEN"
```

**Expected Response (401):**
```json
{
  "error": "Token expired"
}
```

### Invalid Signature Token

```bash
curl http://localhost:8000/api/users/123 \
  -H "Authorization: Bearer $INVALID_SIGNATURE_TOKEN"
```

**Expected Response (401):**
```json
{
  "error": "Invalid token"
}
```

### SQL Injection Attempt

```bash
curl "http://localhost:8000/api/users/1'%20OR%20'1'='1"
```

**Expected Response (400):**
```json
{
  "error": "Bad Request"
}
```

### Path Traversal Attempt

```bash
curl "http://localhost:8000/api/users/../../../etc/passwd"
```

**Expected Response (400):**
```json
{
  "error": "Bad Request"
}
```

### Rate Limit Exceeded

```bash
# Send many requests quickly
for i in $(seq 1 150); do
  curl -s -o /dev/null -w "%{http_code}\n" \
    http://localhost:8000/api/products
done
```

**Expected:** First ~100 return `200`, remaining return `429`

### Oversized Payload

```bash
# Generate a large payload (>1MB)
python3 -c "print('{\"data\":\"' + 'x'*2000000 + '\"}')" | \
  curl -X POST http://localhost:8000/api/orders \
    -H "Authorization: Bearer $USER_123_TOKEN" \
    -H "Content-Type: application/json" \
    -d @-
```

**Expected Response (413):**
```json
{
  "error": "Payload Too Large"
}
```
