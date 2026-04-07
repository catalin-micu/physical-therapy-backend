"""Quick smoke-test for imports and security helpers (no DB required)."""

import sys

sys.path.insert(0, "src")

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_access_token,
    decode_refresh_token,
    hash_password,
    verify_password,
)
from app.main import app

# Password hashing
hashed = hash_password("test123")
assert verify_password("test123", hashed)
assert not verify_password("wrong", hashed)

# Access token
access = create_access_token(sub="admin@example.com")
payload = decode_access_token(access)
assert payload["sub"] == "admin@example.com"

# Refresh token
refresh, jti = create_refresh_token(sub="admin@example.com")
rpayload = decode_refresh_token(refresh)
assert rpayload["sub"] == "admin@example.com"
assert rpayload["jti"] == jti

print("All imports OK. Security helpers verified.")
print(f"Routes: {[r.path for r in app.routes]}")
