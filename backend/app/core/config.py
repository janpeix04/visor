from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

envfile = Path(".env")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=envfile.as_posix(), env_file_encoding="utf-8", extra="ignore"
    )

    API_TITLE: str = "Visor Matadepera"
    API_DESCRIPTION: str = "Gestió de mobilitat i accesibilitat de Matadepera"
    API_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"


settings = Settings()
