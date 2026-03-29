from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import engine, Base

# Crea todas las tablas al arracar (en producción usa Alembic)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    description="API REST para gestión de tareas con autenticación JWT",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS - permite que React (localhost:5173) consuma la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers (los irás agregando de a poco) ──────────────────
# from app.api.routes import auth, boards, tasks
# app.include_router(auth.router,   prefix="/auth",   tags=["auth"])
# app.include_router(boards.router, prefix="/boards", tags=["boards"])
# app.include_router(tasks.router,  prefix="/tasks",  tags=["tasks"])


# ── Endpoints de salud ──────────────────────────────────────
@app.get("/", tags=["root"])
def root():
    return {"message": f"Bienvenido a {settings.APP_NAME}", "status": "ok"}


@app.get("/health", tags=["root"])
def health_check():
    return {"status": "ok", "debug": settings.DEBUG}
