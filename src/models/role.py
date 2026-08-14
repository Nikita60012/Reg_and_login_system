from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from src.models.user import Base


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True, unique=True, nullable=False)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)

    users = relationship("User", back_populates="role")

    permissions = relationship("Permission",
                               secondary="role_permissions",
                               back_populates="roles",
                               cascade="all, delete-orphan",
                               passive_deletes=True)
