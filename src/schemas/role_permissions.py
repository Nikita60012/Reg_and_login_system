from pydantic import BaseModel


class RolePermissionData(BaseModel):
    role_id: int
    permission_id: int


class RolePermissionsData(BaseModel):
    role_id: int
    permission_ids: list[int]


class RolesPermissionData(BaseModel):
    role_ids: list[int]
    permission_id: int
