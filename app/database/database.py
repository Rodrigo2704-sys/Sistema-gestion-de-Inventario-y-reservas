from datetime import datetime, timezone
# Corregido: Agregado Numeric y removido relationship de aquí
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Numeric
from sqlalchemy.orm import relationship 