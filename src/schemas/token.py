from dataclasses import dataclass
from datetime import datetime


@dataclass
class RefToken:
    user_id: int
    token: str
    expire: datetime
    created: datetime


@dataclass
class TokenInfo(RefToken):
    id: int
