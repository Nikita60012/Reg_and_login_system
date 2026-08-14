import logging
from typing import NoReturn

import jwt
from fastapi import HTTPException


def invalid_token(e: jwt.InvalidTokenError) -> NoReturn:
    logging.error(f"Invalid token: {e}")
    raise HTTPException(
        status_code=401,
        detail=f"Invalid token: {e}"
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


def invalid_email_or_password() -> NoReturn:
    logging.error(f"Invalid email or password")
    raise HTTPException(
        status_code=401,
        detail="Invalid email or password"
    )


def not_authenticated_error() -> NoReturn:
    logging.error(f"Unauthorized error, not authenticated")
    raise HTTPException(
        status_code=401,
        detail="Unauthorized error, not authenticated"
    )
