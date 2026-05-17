from functools import lru_cache

from pydantic import AnyHttpUrl, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "AI Financial Forecasting Dashboard"
    database_url: str = "postgresql+psycopg://forecast:forecast@localhost:5432/forecast"
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 720
    demo_username: str = "demo@hotel.ai"
    demo_password: str = "demo123"
    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    backend_cors_origins: list[AnyHttpUrl] | list[str] = ["http://localhost:5173"]
    reports_dir: str = "reports"
    model_store_dir: str = "model_store"

    @field_validator("backend_cors_origins", mode="before")
    @classmethod
    def parse_cors(cls, value: str | list[str]) -> list[str]:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
