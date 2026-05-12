#!/bin/bash
# Pre-generated JWT tokens for testing
# Source this file: source test-tokens.sh
# Generated: 2026-05-12T19:06:59.417630Z
# Secret: test-secret-key-do-not-use-in-production
#
# Valid tokens expire in 5 years.
# To regenerate: python generate-tokens.py

# ============ Valid Tokens ============

# Admin user (role: admin, user_id: 1)
export ADMIN_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMSIsInVzZXJuYW1lIjoiYWRtaW4iLCJyb2xlIjoiYWRtaW4iLCJpYXQiOjE3Nzg2MTI4MTksImV4cCI6MTkzNjI5MjgxOX0.G6XKQEKRLCSp7pkfne6L1hFS50-vTZSbE_5hd3dDOAY"

# Regular user Alice (role: user, user_id: 123)
export USER_123_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTIzIiwidXNlcm5hbWUiOiJhbGljZSIsInJvbGUiOiJ1c2VyIiwiaWF0IjoxNzc4NjEyODE5LCJleHAiOjE5MzYyOTI4MTl9.HHxquJ_VBX4D7p8GBg8Equy0xHqCf7TYkFQQM3ggMSI"

# Regular user Bob (role: user, user_id: 456)
export USER_456_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiNDU2IiwidXNlcm5hbWUiOiJib2IiLCJyb2xlIjoidXNlciIsImlhdCI6MTc3ODYxMjgxOSwiZXhwIjoxOTM2MjkyODE5fQ.3g9RFUkvj8zyelMoiyj95vgb6GeUpWRUPNU9fjXh--U"

# Guest user (role: guest, user_id: 999)
export GUEST_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiOTk5IiwidXNlcm5hbWUiOiJndWVzdCIsInJvbGUiOiJndWVzdCIsImlhdCI6MTc3ODYxMjgxOSwiZXhwIjoxOTM2MjkyODE5fQ.YOAzPB226U4b2Zj07dwy-693JRyyQfYKZ14q8z5zI4g"

# ============ Invalid Tokens (for testing) ============

# Expired token (expired in January 2020)
export EXPIRED_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTIzIiwidXNlcm5hbWUiOiJhbGljZSIsInJvbGUiOiJ1c2VyIiwiaWF0IjoxNTc3ODM2ODAwLCJleHAiOjE1Nzc5MjMyMDB9.fZUj4UcjDZzFRphy0CXue1qOZBDShc0O-_EKuN9xrP8"

# Token signed with wrong secret key
export INVALID_SIGNATURE_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTIzIiwidXNlcm5hbWUiOiJhbGljZSIsInJvbGUiOiJ1c2VyIiwiaWF0IjoxNzc4NjEyODE5LCJleHAiOjE4MTAxNDg4MTl9.R6ofBjTN0vsjbr5jMAS9ZRtrQ8OcBSLVGNOWl3qFIGA"

# Malformed token (not valid JWT format)
export MALFORMED_TOKEN="this.is.not.a.valid.jwt.token"

# Token with no expiration claim (missing exp field)
export NO_EXPIRY_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTIzIiwidXNlcm5hbWUiOiJhbGljZSIsInJvbGUiOiJ1c2VyIn0.fKx6eC4uc4s_BWM380K3FA2qXiS8qD0Uhnmzhs55F-k"

echo "Test tokens loaded successfully!"
echo "Valid tokens: ADMIN_TOKEN, USER_123_TOKEN, USER_456_TOKEN, GUEST_TOKEN"
echo "Invalid tokens: EXPIRED_TOKEN, INVALID_SIGNATURE_TOKEN, MALFORMED_TOKEN, NO_EXPIRY_TOKEN"
