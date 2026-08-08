from fastapi import APIRouter

from schemas.user import RegUserData

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
)

@router.post("/add_user", tags=["add_admin"])
async def add_admin():
    return {"message": "Admin added"}

@router.get("/get_user", tags=["get_user"])
async def get_user():
    return {"message": "User data retrieved"}

@router.get("/get_users", tags=["get_users"])
async def get_users():
    return {"message": "Users data retrieved"}

@router.put("/update_user", tags=["update_user"])
async def update_user():
    return {"message": "User data updated"}

@router.post("/grant_access", tags=["grant_access"])
async def grant_access():
    return {"message": "Access granted"}

@router.post("/revoke_access", tags=["revoke_access"])
async def revoke_access():
    return {"message": "Access revoked"}



