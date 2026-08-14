import logging
from typing import NoReturn
from fastapi import HTTPException


def user_not_found() -> NoReturn:
    logging.error(f"User not found")
    raise HTTPException(
        status_code=404,
        detail="User not found"
    )


def users_not_found() -> NoReturn:
    logging.error(f"Users not found")
    raise HTTPException(
        status_code=404,
        detail="Users not found"
    )


def token_not_found() -> NoReturn:
    logging.error(f"Token not found")
    raise HTTPException(
        status_code=404,
        detail="Token not found"
    )


def tokens_not_found() -> NoReturn:
    logging.error(f"Tokens not found")
    raise HTTPException(
        status_code=404,
        detail="Tokens not found"
    )


def resource_not_found(resource: str, identifier: str | int = None) -> NoReturn:
    detail = f"{resource} not found" + (f": {identifier}" if identifier else "")
    logging.error(detail)
    raise HTTPException(status_code=404,
                        detail=detail)


def resources_not_found(resource: str) -> NoReturn:
    detail = f"{resource} not found"
    logging.error(detail)
    raise HTTPException(status_code=404,
                        detail=detail)
