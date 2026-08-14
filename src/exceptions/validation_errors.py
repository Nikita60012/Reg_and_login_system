import logging
from logging import Logger
from typing import NoReturn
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


def user_already_exists(email: str) -> NoReturn:
    logging.info(f"User {email} already exists")
    raise HTTPException(
        status_code=400,
        detail=f"User {email} already exists"
    )


def cleanup_failed(e: Exception, logger: Logger) -> None:
    logger.error(f"Cleanup failed: {e}")


def permission_already_exists(name: str) -> NoReturn:
    logging.error(f"Permission {name} already exists")
    raise HTTPException(
        status_code=400,
        detail=f"Permission {name} already exists"
    )


def role_already_exists(name: str) -> NoReturn:
    logging.error(f"Role {name} already exists ")
    raise HTTPException(
        status_code=400,
        detail=f"Role {name} already exists"
    )


def some_permissions_not_found(missing: list[int]) -> NoReturn:
    logging.error(f"Some permissions not found: {missing}")
    raise HTTPException(
        status_code=400,
        detail=f"Some permissions not found: {missing}"
    )


def one_permission_not_found(missing: int) -> NoReturn:
    logging.error(f"One permission not found: {missing}")
    raise HTTPException(
        status_code=422,
        detail=f"One permission not found: {missing}"
    )


def some_roles_not_found(missing: list[int]) -> NoReturn:
    logging.error(f"Some roles not found: {missing}")
    raise HTTPException(
        status_code=400,
        detail=f"Some roles not found: {missing}"
    )


def one_role_not_found(missing: int) -> NoReturn:
    logging.error(f"One role not found: {missing}")
    raise HTTPException(
        status_code=422,
        detail=f"One role not found: {missing}"
    )

def role_permission_connection_already_exists(role_id: int, permission_id: int) -> NoReturn:
    logging.error(f"Role {role_id} and Permission {permission_id} connection already exists")
    raise HTTPException(
        status_code=400,
        detail=f"Role {role_id} and Permission {permission_id} already exists"
    )