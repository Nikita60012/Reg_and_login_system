import logging
from typing import NoReturn
from fastapi import HTTPException


def user_blocked(user_id: int) -> NoReturn:
    logging.error(f"User {user_id} blocked")
    raise HTTPException(
        status_code=403,
        detail=f"User blocked"
    )


def access_token_expire_error() -> NoReturn:
    logging.error(f"Unauthorized error, access token is expired")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, access token is expired"
    )


def refresh_token_expire_error() -> NoReturn:
    logging.error(f"Unauthorized error, refresh token is expired. Redirect to login")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, refresh token is expired. Redirect to login"
    )

def not_authenticated_error() -> NoReturn:
    logging.error(f"Unauthorized error, not authenticated")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, not authenticated"
    )

def permission_denied_error(resource: str, action: str) -> NoReturn:
    logging.error(f"Unauthorized error, permission denied. Need {resource}.{action}")
    raise HTTPException(
        status_code=403,
        detail=f"Unauthorized error, permission denied. Need {resource}.{action}"
    )

def not_is_superuser(user_id: int) -> NoReturn:
    logging.error(f"User {user_id} try to use admin privilege")
    raise HTTPException(
        status_code=403,
        detail=f"User {user_id} is not a superuser"
    )
