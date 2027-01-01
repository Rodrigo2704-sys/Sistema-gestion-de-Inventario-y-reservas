from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from app.core.database import Base
from app.core.recursos.py import recursos

def ahora_utc():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class UsuariosModel(Base):
    __tablename__ = "recursos"

    id=Column(Integer,primary_key=True,index=True)
    categoria_id=Column(Integer,nullable=False)
    nombre=Column(String(100),nullable=False,index=True)
    description=Column(String(255),nullable=False)
    total_stock=Column(Integer,nullable=False)
    stock_disponible=Column(Integer,nullable=False)
    estado=Column(Integer,nullable=False,default=recursos.activo,index=True)
    creado_en=Column(DateTime,nullable=False,server_default=ahora_utc)

    categorias=relationship("CategoriasEntrada",back_populates="recursos")