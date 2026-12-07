from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict({"env_file": "./.env"})

    telegram_webhook_secret: SecretStr
    telegram_bot_token: SecretStr


@lru_cache
def get_settings() -> Settings:
    return Settings()
