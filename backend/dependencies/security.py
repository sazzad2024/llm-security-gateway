import os
from fastapi import Security, HTTPException, status
from fastapi.security.api_key import APIKeyHeader
from pydantic import BaseModel

API_KEY_NAME = "X-Api-Key"

from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)
security_bearer = HTTPBearer(auto_error=False)

# Static key validation for demonstration
VALID_API_KEYS = {
    "admin-key-123": {"role": "admin", "permissions": ["all"]},
    "user-key-456": {"role": "user", "permissions": ["chat"]}
}

class UserContext(BaseModel):
    api_key: str
    role: str
    permissions: list

async def get_current_user(
    api_key_h: str = Security(api_key_header),
    api_key_b: HTTPAuthorizationCredentials = Security(security_bearer)
) -> UserContext:
    # Try header first, then bearer token
    token = api_key_h or (api_key_b.credentials if api_key_b else None)
    
    if token in VALID_API_KEYS:
        context = VALID_API_KEYS[token]
        return UserContext(
            api_key=token,
            role=context["role"],
            permissions=context["permissions"]
        )
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing API Key"
    )

async def require_admin(user: UserContext = Security(get_current_user)):
    if user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Requires admin privileges"
        )
    return user
