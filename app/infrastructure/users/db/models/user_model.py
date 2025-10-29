import uuid

from sqlalchemy import Boolean, Column, DateTime, Enum, String, func

from app.core.db.db_config import Base


class UserModel(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    cpf_cnpj = Column(String, nullable=False, unique=True)
    phone = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(Enum("ADMIN", "CLIENT", name="user_roles"), nullable=False, default="CLIENT")
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
