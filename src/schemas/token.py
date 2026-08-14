from datetime import datetime
from pydantic import BaseModel


class TokenData(BaseModel):
    user_id: int
    token: str
    expire: datetime
    created: datetime

    class Config:
        from_attributes = True


class FullTokenData(TokenData):
    id: int
