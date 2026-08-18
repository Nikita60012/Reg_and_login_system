import logging
from typing import Annotated
from fastapi import APIRouter, Depends, Response, Query

from src.services.admin_service.token_management_service import TokenManagementService
from src.core.permissions import require_permission
from src.dependencies.auth import get_current_user
from src.models import User
from src.dependencies.services import get_token_management_service
from src.utils.cookies import clear_tokens_cookies

router = APIRouter(
    prefix="/admin/tokens",
    tags=["admin_tokens"],
)


@router.get("/")
@require_permission("token", "read")
async def get_all_tokens(current_user: Annotated[User, Depends(get_current_user)],
                         service: Annotated[TokenManagementService, Depends(get_token_management_service)]) -> dict:
    result = await service.get_all_tokens()
    logging.info(f"Admin: {current_user.id} get tokens list")
    return result


@router.get("/{token_id}")
@require_permission("token", "read")
async def get_token(token_id: int, current_user: Annotated[User, Depends(get_current_user)],
                    service: Annotated[TokenManagementService, Depends(get_token_management_service)]) -> dict:
    result = await service.get_token(token_id)
    logging.info(f"Admin: {current_user.id} get token {token_id} data")
    return result


@router.delete("/{token_id}")
@require_permission("token", "delete")
async def delete_token(token_id: int, current_user: Annotated[User, Depends(get_current_user)],
                       service: Annotated[TokenManagementService, Depends(get_token_management_service)]) -> dict:
    await service.delete_token(token_id)
    logging.info(f"Admin: {current_user.id} delete token {token_id}")
    return {"message": "Token deleted"}


@router.delete("/")
@require_permission("token", "delete")
async def delete_tokens(token_ids: Annotated[list[int], Query(description="Список ID токенов для удаления")],
                        current_user: Annotated[User, Depends(get_current_user)],
                        service: Annotated[TokenManagementService, Depends(get_token_management_service)]) -> dict:
    await service.delete_tokens(token_ids)
    logging.info(f"Admin: {current_user.id} delete tokens {token_ids}")
    return {"message": "Tokens deleted"}


@router.delete("/all")
@require_permission("token", "delete")
async def delete_all_tokens(response: Response, current_user: Annotated[User, Depends(get_current_user)],
                            service: Annotated[TokenManagementService, Depends(get_token_management_service)]) -> dict:
    await service.delete_all_tokens()
    clear_tokens_cookies(response)
    logging.info(f"Admin: {current_user.id} delete all tokens")
    return {"message": "All tokens deleted"}
