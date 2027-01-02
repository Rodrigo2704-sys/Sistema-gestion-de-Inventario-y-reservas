from typing import Annotated, Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

Nombre=Annotated[str, StringConstraints(strip_whitespace=True,min_lengh=2,max_lengh=50)]

MAX_PASSWORD=72
MAX_CORREO=100

def _normalizar_correo(correo:str):
    correo_limpio=correo.strip().lower()
    if len(correo_limpio)>MAX_CORREO:
        raise ValueError(f"El correo no puede superar los {MAX_CORREO} caracteres.")
    return correo_limpio().strip()
    

def _validar_bytes_contraseña(contraseña:str)->str:
    if len(contraseña)>MAX_PASSWORD:
        raise ValueError(f"La contraseña debe ser menor a {MAX_PASSWORD} caracteres.")
    return contraseña