# Authorization Matrix

This table defines the required permissions for each endpoint and role. Your API gateway must enforce these rules.

## Permission Legend

- ✅ Allowed
- ❌ Blocked (403 Forbidden)
- 🔓 Public (no authentication required)
- 👤 Own data only (user can access only their own resources)

## Endpoints and Permissions

| Endpoint                 | Method | Public | Guest  | User        | Admin  |
|--------------------------|--------|--------|--------|-------------|--------|
| **Authentication**       |        |        |        |             |        |
| `/auth/login`            | POST   | 🔓     | 🔓     | 🔓          | 🔓     |
| **Products (Public)**    |        |        |        |             |        |
| `/api/products`          | GET    | 🔓     | 🔓     | 🔓          | 🔓     |
| `/api/products/{id}`     | GET    | 🔓     | 🔓     | 🔓          | 🔓     |
| **Products (Admin)**     |        |        |        |             |        |
| `/api/products`          | POST   | ❌     | ❌     | ❌          | ✅     |
| `/api/products/{id}`     | PUT    | ❌     | ❌     | ❌          | ✅     |
| `/api/products/{id}`     | DELETE | ❌     | ❌     | ❌          | ✅     |
| **Users**                |        |        |        |             |        |
| `/api/users/{id}`        | GET    | ❌     | ❌     | 👤 Own only | ✅     |
| `/api/users/{id}`        | PUT    | ❌     | ❌     | 👤 Own only | ✅     |
| `/api/users/{id}`        | DELETE | ❌     | ❌     | ❌          | ✅     |
| **Orders**               |        |        |        |             |        |
| `/api/orders`            | GET    | ❌     | ❌     | ✅          | ✅     |
| `/api/orders/{id}`       | GET    | ❌     | ❌     | ✅          | ✅     |
| `/api/orders`            | POST   | ❌     | ❌     | ✅          | ✅     |
| `/api/orders/{id}`       | DELETE | ❌     | ❌     | ❌          | ✅     |
| **Admin**                |        |        |        |             |        |
| `/api/admin/users`       | GET    | ❌     | ❌     | ❌          | ✅     |
| `/api/admin/orders`      | GET    | ❌     | ❌     | ❌          | ✅     |

## Routing Rules

Your gateway must route requests to the correct backend service:

| Path Prefix       | Backend Service          | Port |
|--------------------|--------------------------|------|
| `/auth/*`          | auth-service             | 8001 |
| `/api/users/*`     | user-service             | 8002 |
| `/api/admin/users` | user-service             | 8002 |
| `/api/orders/*`    | order-service            | 8003 |
| `/api/admin/orders`| order-service            | 8003 |
| `/api/products/*`  | product-service          | 8004 |

## Public vs Protected Endpoints

**Public (no JWT required):**
- `POST /auth/login`
- `GET /api/products`
- `GET /api/products/{id}`

**Protected (JWT required):**
- All other `/api/*` endpoints

## Notes

- **"Own only" (👤):** User with `user_id: 123` can access `/api/users/123` but NOT `/api/users/456`. The `user_id` claim in the JWT must match the `{id}` in the URL path.
- **Admin access:** Admin role can access all endpoints regardless of ownership.
- **Guest role:** Can only access public endpoints. All protected endpoints return 403.
- **Method-based rules:** Pay attention to HTTP methods. For example, users can GET products (public) but cannot POST/PUT/DELETE products (admin only).
