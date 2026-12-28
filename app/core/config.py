"""
Prepara y valida la configuración del entorno antes de que arranque la aplicación:
1. Identifica si el sistema opera en desarrollo o en producción.
2. Comprueba que no falten variables críticas clave secreta, base de datos.
3. Define los orígenes permitidos (CORS), es decir, desde qué URLs
   el navegador puede hacer peticiones a la API.
"""

import os
import warnings
from dotenv import load_dotenv

load_dotenv()

ENTORNO = os.getenv("ENTORNO", "desarrollo").strip().lower()
if ENTORNO not in {"desarrollo", "produccion"}:
    raise ValueError(
        f"ENTORNO '{ENTORNO}' no valido. Usa 'desarrollo' o 'produccion'."
    )
ES_PRODUCCION = ENTORNO == "produccion"

SECRET_KEY = os.getenv("SECRET_KEY", "").strip()
if not SECRET_KEY:
    raise ValueError(
        "ERROR CRITICO DE SEGURIDAD: La variable 'SECRET_KEY' no esta definida en el archivo .env."
    )

if len(SECRET_KEY) < 32:
    if ES_PRODUCCION:
        raise ValueError(
            "SECRET_KEY debe tener al menos 32 caracteres en produccion."
        )
    warnings.warn(
        "SECRET_KEY tiene menos de 32 caracteres; usa una clave larga en produccion.",
        stacklevel=2,
    )

JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256").strip()
if JWT_ALGORITHM not in {"HS256", "HS384", "HS512"}:
    raise ValueError(
        f"JWT_ALGORITHM '{JWT_ALGORITHM}' no permitido. Usa HS256, HS384 o HS512."
    )

try:
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
except ValueError as exc:
    raise ValueError("ACCESS_TOKEN_EXPIRE_MINUTES debe ser un numero entero.") from exc

if ACCESS_TOKEN_EXPIRE_MINUTES <= 0:
    raise ValueError("ACCESS_TOKEN_EXPIRE_MINUTES debe ser mayor que 0.")

DATABASE_URL = os.getenv("DATABASE_URL", "").strip()
if ES_PRODUCCION and not DATABASE_URL:
    raise ValueError("DATABASE_URL es obligatoria en produccion.")

_ORIGENES_DEV = (
    "http://127.0.0.1:5500,http://localhost:5500,"
    "http://127.0.0.1:8080,http://localhost:8080"
)

_origenes = os.getenv("CORS_ORIGINS", "").strip()
if ES_PRODUCCION and not _origenes:
    raise ValueError("CORS_ORIGINS es obligatoria en produccion.")

## Normaliza sin barra final para empatar con el header Origin del navegador.
CORS_ORIGINS = [
    origen.strip().rstrip("/")
    for origen in (_origenes or _ORIGENES_DEV).split(",")
    if origen.strip()
]

if ES_PRODUCCION and "*" in CORS_ORIGINS:
    raise ValueError("CORS_ORIGINS no puede ser '*' en produccion.")