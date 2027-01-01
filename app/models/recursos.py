from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.recursos import recursos 

def ahora_utc():
    return datetime.now(timezone.utc).replace(tzinfo=None)

class RecursosModel(Base):
    __tablename__ = "recursos"

    id = Column(Integer, primary_key=True, index=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)
    nombre = Column(String(100), nullable=False, index=True)
    descripcion = Column(String(255), nullable=False)
    total_stock = Column(Integer, nullable=False)
    stock_disponible = Column(Integer, nullable=False)
    estado = Column(Integer, nullable=False, default=recursos.activo, index=True)
    creado_en = Column(DateTime, nullable=False, default=ahora_utc)

    __table_args__ = (
        CheckConstraint("total_stock >= 0", name="chk_total_stock"),
        CheckConstraint("stock_disponible >= 0 AND stock_disponible <= total_stock", name="chk_stock_valido"),
    )

    # Relaciones
    categoria = relationship("CategoriasModel", back_populates="recursos")
    movimientos = relationship("MovimientosStockModel", back_populates="recurso")
    reservas = relationship("ReservasModel", back_populates="recurso")
