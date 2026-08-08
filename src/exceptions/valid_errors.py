import logging
from typing import NoReturn

import jwt
from fastapi import HTTPException

def invalid_email() -> NoReturn:
    logging.error(f"Invalid email")
    raise HTTPException(
        status_code=400,
        detail="Invalid email"
    )

def invalid_password() -> NoReturn:
    logging.error(f"Invalid password")
    raise HTTPException(
        status_code=400,
        detail="Invalid password"
    )

def invalid_email_or_password() -> NoReturn:
    logging.error(f"Invalid email or password")
    raise HTTPException(
        status_code=401,
        detail="Invalid email or password"
    )

def user_not_found() -> NoReturn:
    logging.error(f"User not found")
    raise HTTPException(
        status_code=404,
        detail="User not found"
    )

def user_already_exists(email: str) -> NoReturn:
    logging.info(f"User {email} already exists")
    raise HTTPException(
        status_code=400,
        detail=f"User {email} already exists"
    )

def token_not_found() -> NoReturn:
    logging.error(f"Token not found")
    raise HTTPException(
        status_code=404,
        detail="Token not found"
    )

def invalid_token(e: jwt.InvalidTokenError) -> NoReturn:
    logging.error(f"Invalid token: {e}")
    raise HTTPException(
        status_code=401,
        detail=f"Invalid token: {e}"
    )