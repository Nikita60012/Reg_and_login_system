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
    logging.error(f"Unauthorized error, access token is expired. Redirect to login")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, access token is expired. Redirect to login"
    )

def refresh_token_expire_error() -> NoReturn:
    logging.error(f"Unauthorized error, refresh token is expired")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, refresh token is expired"
    )