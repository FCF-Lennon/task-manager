from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    # Base de datos
    DATABASE_URL: str = "postgresql://admin:secret@localhost:5432/taskmanager"

    # JWT
    SECRET_KEY: str = "cambia-esto-por-una-clave-segura-en-produccion"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # App
    APP_NAME: str = "Task Manager API"
    DEBUG: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"        # ignora variables extra del .env
    )


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()