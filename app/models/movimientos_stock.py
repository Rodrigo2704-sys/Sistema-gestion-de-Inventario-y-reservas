from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, CheckConstraint, func
from sqlalchemy.orm import relationship
from app.core.database import Base

class MovimientosStockModel(Base):
    __tablename__ = "movimientos_stock"

    id = Column(Integer, primary_key=True, index=True)
    recurso_id = Column(Integer, ForeignKey("recursos.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    tipo = Column(Integer, nullable=False)  #  1=entrada, 2=salida, 3=ajuste
    cantidad = Column(Integer, nullable=False)
    motivo = Column(String(255), nullable=False)
    creado_en = Column(DateTime, nullable=False, server_default=func.now())

    # Validación a nivel de base de datos
    __table_args__ = (
        CheckConstraint("cantidad > 0", name="chk_cantidad_movimiento"),
    )

    # Relaciones
    recurso = relationship("RecursosModel", back_populates="movimientos")
    usuario = relationship("UsuariosModel", back_populates="movimientos")
