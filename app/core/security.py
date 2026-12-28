from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt
from passlib.context import CryptContext

from app.core.config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    JWT_ALGORITHM,
    SECRET_KEY,
)

# Bcrypt: estándar para guardar contraseñas con sal y costo configurable.
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Extrae el token de la cabecera "Authorization: Bearer ..." y apunta al login en Docs.
autenticacion = OAuth2PasswordBearer(tokenUrl="/usuarios/login")

# Límite máximo en bytes UTF-8 que soporta bcrypt (no siempre coincide con caracteres).
MAX_BCRYPT_BYTES = 72


# Genera el hash seguro de la contraseña validando primero el límite de bytes.
def hash_password(contraseña: str) -> str:
    if len(contraseña.encode("utf-8")) > MAX_BCRYPT_BYTES:
        raise ValueError("La contraseña es demasiada larga.")
    return pwd_context.hash(contraseña)


# Compara la contraseña ingresada contra el hash guardado sin lanzar fallos al exterior.
def verificar_contraseña(contraseña_ingresada: str, hash_guardado: str) -> bool:
    if len(contraseña_ingresada.encode("utf-8")) > MAX_BCRYPT_BYTES:
        return False
    try:
        return pwd_context.verify(contraseña_ingresada, hash_guardado)
    except (ValueError, TypeError):
        return False


# Construye y firma el JWT con fecha de emisión (iat) y expiración (exp) en UTC.
def crear_token(datos: dict, tiempo_expiracion: timedelta | None = None) -> str:
    ahora = datetime.now(timezone.utc)
    expiracion = ahora + (
        tiempo_expiracion or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    payload = {**datos, "iat": ahora, "exp": expiracion}
    return jwt.encode(payload, SECRET_KEY, algorithm=JWT_ALGORITHM)


# Decodifica y valida firma, expiración, sujeto (sub) y tipo de token_version.
def decodificar_token(token: str = Depends(autenticacion)) -> dict:
    credenciales_invalidas = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token invalido o expiracion vencida.",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        contenido = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[JWT_ALGORITHM],
            options={"require": ["exp", "sub"]},
        )
    except jwt.PyJWTError as exc:
        raise credenciales_invalidas from exc

    # El sujeto identifica al usuario (normalmente ID o correo en texto).
    sub = contenido.get("sub")
    if not isinstance(sub, str) or not sub:
        raise credenciales_invalidas

    # En Python bool hereda de int (True == 1, False == 0), así que se excluye explícitamente.
    # La comparación contra el valor guardado en BD se hace luego al cargar el usuario.
    token_version = contenido.get("token_version", 0)
    if not isinstance(token_version, int) or isinstance(token_version, bool):
        raise credenciales_invalidas

    return {"sub": sub, "token_version": token_version}


# Dependencia rápida cuando solo necesitas el identificador del usuario ya validado.
def verificar_token(payload: dict = Depends(decodificar_token)) -> str:
    return payload["sub"]