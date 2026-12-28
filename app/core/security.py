from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from app.core.config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    JWT_ALGORITHM,
    SECRET_KEY,
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Extrae el token de la cabecera "Authorization: Bearer ..." de la peticion.
autenticacion = OAuth2PasswordBearer(tokenUrl="/usuarios/login")

# Limite de bytes en UTF-8 que soporta bcrypt.
MAX_BCRYPT_BYTES = 72


def hash_password(contraseña: str) -> str:
    if len(contraseña.encode("utf-8")) > MAX_BCRYPT_BYTES:
        raise ValueError("La contraseña es demasiada larga.")
    return pwd_context.hash(contraseña)


def verificar_contraseña(contraseña_ingresada: str, hash_guardado: str) -> bool:
    if len(contraseña_ingresada.encode("utf-8")) > MAX_BCRYPT_BYTES:
        return False
    try:
        return pwd_context.verify(contraseña_ingresada, hash_guardado)
    except (ValueError, TypeError):
        return False
