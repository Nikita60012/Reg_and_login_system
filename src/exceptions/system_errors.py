import logging
from typing import NoReturn
from fastapi import HTTPException


def internal_server_error(error: Exception) -> NoReturn:
    logging.error(f"Internal server error: {error}")
    raise HTTPException(
        status_code=500,
        detail="Internal server error"
    )


def database_unavailable() -> NoReturn:
    logging.error("Database unavailable")
    raise HTTPException(
        status_code=503,
        detail="Database is temporarily unavailable"
    )
