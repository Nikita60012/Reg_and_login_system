from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship

from src.models.user import Base


class Permission(Base):
    __tablename__ = "permissions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, unique=True, nullable=False)
    name = Column(String, unique=True, nullable=False)
    resource = Column(String, nullable=False)
    action = Column(String, nullable=False)
    description = Column(String)

    roles = relationship("Role",
                         secondary="role_permissions",
                         back_populates="permissions")
