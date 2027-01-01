#es el archivo al que apunta el servidor para armar toda la aplicación, reune a archivos como config, rate limit y los CORS.

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.api.v1.router import api_router
from app.core.config import CORS_ORIGINS, ES_PRODUCCION
from app.core.rate_limit import limiter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)

app = FastAPI(
    title="Sistema de Gestión de Reservas e Inventario",
    version="1.0.0",
    description="API desarrollada con FastAPI y SQLAlchemy",
    docs_url=None if ES_PRODUCCION else "/docs",
    redoc_url=None if ES_PRODUCCION else "/redoc",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

#es una regla de seguridad del navegador que controla si una página web de un origen puede pedir datos o llamar a la API de otro origen.
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/", tags=["Raíz"])
def read_root():
    return {"status": "ok", "service": "reservas-inventario"}