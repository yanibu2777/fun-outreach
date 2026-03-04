import os
from fastapi import Cookie, HTTPException, status
from jose import JWTError, jwt
from models.response_models import UserSession

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-in-prod")
ALGORITHM = "HS256"


def require_auth(session_token: str | None = Cookie(default=None)) -> UserSession:
    if not session_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
        )
    try:
        payload = jwt.decode(session_token, JWT_SECRET, algorithms=[ALGORITHM])
        return UserSession(**payload)
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session",
        )
