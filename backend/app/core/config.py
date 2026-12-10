
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):

    app_name: str = "AI Job Search & Application Assistant"
    environment: str = "development"
    debug: bool = True

    database_url: str | None = None

    gemini_api_key: SecretStr | None = None
    gemini_model: str = "gemini-3.8-flash"

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env.local",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
