from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    pdf_render_secret: str = ""
    ha_mode: str = "live"
    ha_enable_docs: bool = False
    gotenberg_url: str = "http://127.0.0.1:3000"
    gotenberg_timeout_seconds: float = 45.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
