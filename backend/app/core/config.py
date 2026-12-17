from functools import lru_cache
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Central configuration for MARP AI."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    MARP_ENV: Literal["development", "testing", "production"] = "development"
    DEBUG: bool = True

    AI_PROVIDER: Literal["nvidia", "openai", "google"] = "nvidia"
    AI_MODEL: str | None = None

    NVIDIA_API_KEY: SecretStr | None = None
    NVIDIA_BASE_URL: str | None = None

    OPENAI_API_KEY: SecretStr | None = None
    GOOGLE_API_KEY: SecretStr | None = None


@lru_cache
def get_settings() -> Settings:
    """Return a cached application settings instance."""
    return Settings()


settings = get_settings()
