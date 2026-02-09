from functools import lru_cache
from pydantic import AnyUrl
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    
    # =========================
    # Database (Neon)
    # =========================
    DATABASE_URL: AnyUrl = Field(..., env="DATABASE_URL")

    DB_POOL_SIZE: int = 5
    DB_MAX_OVERFLOW: int = 10
    DB_POOL_TIMEOUT: int = 30
    # =========================
    # Security / JWT
    # =========================
    SECRET_KEY: str = "change-this-in-production-32-char-min"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    BACKEND_CORS_ORIGINS: list[str] = [
        "http://127.0.0.1:8000",
    ]

    # =========================
    # Environment
    # =========================
    ENVIRONMENT: str = "development"  # development | testing | production

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
