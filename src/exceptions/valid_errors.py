import logging
from logging import Logger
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


def users_not_found() -> NoReturn:
    logging.error(f"Users not found")
    raise HTTPException(
        status_code=404,
        detail="Users not found"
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


def tokens_not_found() -> NoReturn:
    logging.error(f"Tokens not found")
    raise HTTPException(
        status_code=404,
        detail="Tokens not found"
    )


def invalid_token(e: jwt.InvalidTokenError) -> NoReturn:
    logging.error(f"Invalid token: {e}")
    raise HTTPException(
        status_code=401,
        detail=f"Invalid token: {e}"
    )

def role_not_found() -> NoReturn:
    logging.error(f"Roles not found")
    raise HTTPException(
        status_code=404,
        detail="Roles not found"
    )

def roles_not_found() -> NoReturn:
    logging.error(f"Roles not found")
    raise HTTPException(
        status_code=404,
        detail="Roles not found"
    )

def permission_not_found() -> NoReturn:
    logging.error(f"Permission not found")
    raise HTTPException(
        status_code=404,
        detail="Permission not found"
    )

def permissions_not_found() -> NoReturn:
    logging.error(f"Permissions not found")
    raise HTTPException(
        status_code=404,
        detail="Permissions not found"
    )

def role_or_permission_not_found() -> NoReturn:
    logging.error(f"Role or permission not found")
    raise HTTPException(
        status_code=404,
        detail="Role or permission not found"
    )

def role_or_permissions_not_found() -> NoReturn:
    logging.error(f"Role or permissions not found")
    raise HTTPException(
        status_code=404,
        detail="Role or permissions not found"
    )

def roles_or_permission_not_found() -> NoReturn:
    logging.error(f"Roles or permission not found")
    raise HTTPException(
        status_code=404,
        detail="Roles or permission not found"
    )

def roles_or_permissions_not_found() -> NoReturn:
    logging.error(f"Roles permissions not found")
    raise HTTPException(
        status_code=404,
        detail="Roles permissions not found"
    )

def cleanup_failed(e: Exception, logger: Logger) -> NoReturn:
    logger.error(f"Cleanup failed: {e}")

def account_can_be_restored(email: str) -> NoReturn:
    logging.error(f"Account: {email} is existed. It can be restored")
    raise HTTPException(
        status_code=400,
        detail=f"Account: {email} is existed. It can be restored"
    )

def permission_already_exists() -> NoReturn:
    logging.error(f"Permission already exists")
    raise HTTPException(
        status_code=400,
        detail=f"Permission already exists"
    )

def role_already_exists() -> NoReturn:
    logging.error(f"Role already exists")
    raise HTTPException(
        status_code=400,
        detail=f"Role already exists"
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