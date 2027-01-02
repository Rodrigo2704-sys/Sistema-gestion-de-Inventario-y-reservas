from datetime import datetime
from typing import Annotated, Optional
from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    StringConstraints,
    field_validator,
)
from app.core.rol import rol

Nombre = Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=50)]

MAX_PASSWORD = 72
MAX_CORREO = 100

def normalizar_correo(correo: str) -> str:
    correo_limpio = correo.strip().lower()
    if len(correo_limpio) > MAX_CORREO:
        raise ValueError(f"El correo no puede superar los {MAX_CORREO} caracteres.")
    return correo_limpio

def validar_bytes_contraseña(contraseña: str) -> str:
    if len(contraseña.encode("utf-8")) > MAX_PASSWORD:
        raise ValueError(f"La contraseña debe ser menor a {MAX_PASSWORD} bytes.")
    return contraseña

class UsuarioRespuesta(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    rol: rol
    activo: bool
    creado_en: datetime

    model_config = ConfigDict(from_attributes=True)

# Entrada para actualizar perfil (todos los campos son Optional)
class ActualizarUsuario(BaseModel):
    nombre: Optional[Nombre] = None
    email: Optional[EmailStr] = None

    @field_validator("email", mode="before")
    @classmethod
    def limpiar_email(cls, email: Optional[str]) -> Optional[str]:
        if email is None:
            return None
        return normalizar_correo(email) if isinstance(email, str) else email
