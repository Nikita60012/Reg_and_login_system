from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship


Base = declarative_base()


class User(Base):
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, index=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    patronym = Column(String, nullable=True)
    email = Column(String, nullable=False, unique=True, index=True)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True, index=True)
    is_superuser = Column(Boolean, nullable=False, default=False, index=True)
    role_id = Column(Integer, ForeignKey("roles.id", ondelete="SET NULL"), nullable=True)

    role = relationship("Role",
                        back_populates="users",
                        foreign_keys=[role_id])

    tokens = relationship("Token",
                          back_populates="user",
                          cascade="all, delete-orphan",
                          passive_deletes=True,
                          foreign_keys="Token.user_id")
