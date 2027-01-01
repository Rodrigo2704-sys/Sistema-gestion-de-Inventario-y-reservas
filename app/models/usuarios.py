
from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.core.database import Base
from app.core.rol import rol

def ahora_utc():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class UsuariosModel(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)
    rol = Column(Integer, nullable=False, default=rol.user)
    token_version = Column(Integer, nullable=False, default=1)
    activo = Column(Boolean, nullable=False, default=True)
    creado_en = Column(DateTime, nullable=False, server_default=func.now())
