from pydantic import BaseModel


class RoleData(BaseModel):
    name: str
    description: str = None


class FullRoleData(RoleData):
    id: int
