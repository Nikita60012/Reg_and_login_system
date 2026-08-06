import logging

import jwt
from fastapi import HTTPException

def invalid_email_or_password():
    logging.error(f"invalid email or password")
    raise HTTPException(
        status_code=401,
        detail="invalid email or password"
    )

def user_already_exists(email: str):
    logging.info(f"User {email} already exists")
    raise HTTPException(
        status_code=400,
        detail=f"User {email} already exists"
    )

def unexpected_error(e: Exception):
    logging.error(f"Unexpected error: {e}")
    raise HTTPException(
        status_code=500,
        detail="Internal server error"
    )

def expired_access_token():
    logging.error(f"Expired access token")
    raise HTTPException(
        status_code=401,
        detail="Expired access token"
    )

def invalid_token(e: jwt.InvalidTokenError):
    logging.error(f"Invalid token: {e}")
    raise HTTPException(
        status_code=401,
        detail=f"Invalid token: {e}"
    )