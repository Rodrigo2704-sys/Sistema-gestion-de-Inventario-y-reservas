from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.core.database import Base

def ahora_utc():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class UsuariosModel(Base):
    __tablename__ = "categorias"

    id=Column(Integer,primary_key=True,index=True)
    nombre=Column(String(100),nullable=False,unique=True)
    description=Column(String(255),nullable=False)
    activo=Column(Boolean,nullable=False,default=1)
    creado_en=Column(DateTime,nullable=False,server_default=ahora_utc)
    


