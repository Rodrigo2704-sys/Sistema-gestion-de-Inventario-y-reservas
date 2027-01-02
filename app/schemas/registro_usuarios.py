from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)
from app.schemas.usuarios import Nombre, normalizar_correo, validar_bytes_contraseña

# Entrada para Registro (RF-01)
class RegistroUsuarios(BaseModel):
    nombre: Nombre
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=72)
    confirmar_contraseña: str = Field(..., min_length=8, max_length=72)

    @field_validator("email", mode="before")
    @classmethod
    def limpiar_email(cls, email: str) -> str:
        return normalizar_correo(email) if isinstance(email, str) else email

    @field_validator("password")
    @classmethod
    def limpiar_contraseña(cls, contraseña: str) -> str:
        return validar_bytes_contraseña(contraseña)

    @model_validator(mode="after")
    def verificar_contraseña_ingresada(self) -> "RegistroUsuarios":
        if self.password != self.confirmar_contraseña:
            raise ValueError("Las contraseñas deben coincidir.")
        return self

# Entrada para Iniciar Sesion
class UsuarioLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=1, max_length=72)

    @field_validator("email", mode="before")
    @classmethod
    def limpiar_email(cls, email: str) -> str:
        return normalizar_correo(email) if isinstance(email, str) else email

# Salida del Token JWT
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
