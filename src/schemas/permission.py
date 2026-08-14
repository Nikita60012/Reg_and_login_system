from pydantic import BaseModel


class PermissionData(BaseModel):
    name: str
    resource: str
    action: str
    description: str = None

    class Config:
        from_attributes = True


class FullPermissionData(PermissionData):
    id: int
