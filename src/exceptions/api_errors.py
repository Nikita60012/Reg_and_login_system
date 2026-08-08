import logging
from typing import NoReturn

from fastapi import HTTPException

def unexpected_error(e: Exception) -> NoReturn:
    logging.error(f"Unexpected error: {e}")
    raise HTTPException(
        status_code=500,
        detail="Internal server error"
    )

def expired_access_token() -> NoReturn:
    logging.error(f"Expired access token")
    raise HTTPException(
        status_code=401,
        detail="Expired access token"
    )