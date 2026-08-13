"""Single bearer token auth. Localhost-only single-user tool; this defends
against other local processes and drive-by CSRF from pages hitting localhost."""
from fastapi import Header, HTTPException, status

from app.core.config import settings


async def require_token(authorization: str | None = Header(default=None)) -> None:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = authorization.removeprefix("Bearer ").strip()
    if token != settings.bearer_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
