"""
M6r Configuration Management
Strict type-safe environment validation using Pydantic Settings.
"""

from typing import List, Optional

from pydantic import EmailStr, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class SystemSettings(BaseSettings):
    # Flask Configuration
    SECRET_KEY: str
    FLASK_ENV: str = "development"
    DEBUG: bool = False

    # Domain Matrix
    PRIMARY_DOMAIN: str = "m6r.dev"
    LEGACY_DOMAIN: str = "m6r.site"
    ALLOWED_ORIGINS: List[str] = [
        "https://m6r.dev",
        "https://www.m6r.dev",
        "https://m6r.site",
        "https://www.m6r.site",
    ]

    # Intelligence (OpenAI)
    OPENAI_API_KEY: Optional[str] = None
    AI_MODEL: str = "gpt-4-turbo-preview"

    # Infrastructure
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/m6r_db"
    REDIS_URL: str = "redis://localhost:6379/0"
    STRIPE_SECRET_KEY: Optional[str] = None

    # Observability
    SENTRY_DSN: Optional[str] = None
    LOG_LEVEL: str = "INFO"

    # Administrative
    ADMIN_EMAIL: EmailStr = "admin@m6r.dev"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = SystemSettings()
