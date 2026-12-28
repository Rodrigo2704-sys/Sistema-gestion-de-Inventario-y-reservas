from datetime import datetime, timedelta, timezone  # 1. timedelta corregido

from app.core.config import Algoritmo, llave_secreta, token_expiracion
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import jwt
from passlib.context import CryptContext