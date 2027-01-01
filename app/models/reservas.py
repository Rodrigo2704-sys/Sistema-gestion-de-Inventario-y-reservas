from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, CheckConstraint, Index, func
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.reservas import reservas  

class ReservasModel(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, index=True)
    idempotency_key = Column(String(64), nullable=False, unique=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    recurso_id = Column(Integer, ForeignKey("recursos.id"), nullable=False)
    cantidad = Column(Integer, nullable=False)
    fecha_inicio = Column(DateTime, nullable=False)
    fecha_fin = Column(DateTime, nullable=False)
    estado = Column(Integer, nullable=False, default=EstadoReserva.pendiente, index=True)
    creado_en = Column(DateTime, nullable=False, server_default=func.now())

    
    __table_args__ = (
        CheckConstraint("cantidad > 0", name="chk_cantidad_reserva"),
        CheckConstraint("fecha_fin > fecha_inicio", name="chk_fechas_reserva"),
        Index("idx_reserva_fechas", "fecha_inicio", "fecha_fin"),
    )

    # Relaciones
    usuario = relationship("UsuariosModel", back_populates="reservas")
    recurso = relationship("RecursosModel", back_populates="reservas")
