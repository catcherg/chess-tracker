"""Application configuration loaded from environment variables.

All settings are validated by pydantic. Add new configuration here as later
phases need it (Stripe keys, OAuth secrets, etc.).
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # Application
    environment: str = "development"
    debug: bool = True
    secret_key: str = "change-me-in-production"

    # Database
    database_url: str = (
        "postgresql+psycopg://chess:chess@localhost:5432/chess_tracker"
    )

    # CORS — list of allowed frontend origins
    cors_origins: list[str] = ["http://localhost:3000"]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
