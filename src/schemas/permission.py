from pydantic import BaseModel


class PermissionData(BaseModel):
    name: str
    resource: str
    action: str
    description: str = None


class FullPermissionData(PermissionData):
    id: int
