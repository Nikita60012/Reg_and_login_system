from pydantic import BaseModel


class RoleData(BaseModel):
    name: str
    description: str = None

    class Config:
        from_attributes = True


class FullRoleData(RoleData):
    id: int
