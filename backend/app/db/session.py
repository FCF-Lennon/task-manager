from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings

# Motor de base de datos
engine = create_engine(
    settings.DATABASE_URL,
    # pool_pre_ping verifica la conexión antes de usarla
    pool_pre_ping=True,
    # Útil para debug: muestra el SQL generado
    echo=settings.DEBUG,
)

# Fábrica de sesiones
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# Clase base para todos los modelos
class Base(DeclarativeBase):
    pass


# Dependency de FastAPI — se inyecta en cada endpoint
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
