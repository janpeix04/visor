from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

envfile = Path(".env")
BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=envfile.as_posix(), env_file_encoding="utf-8", extra="ignore"
    )

    API_TITLE: str = "Visor Matadepera"
    API_DESCRIPTION: str = "Gestió de mobilitat i accesibilitat de Matadepera"
    API_VERSION: str = "0.1.0"
    API_PREFIX: str = "/api"

    # driver://user:pass@localhost/dbname
    POSTGRES_DRIVER: str = "postgresql+asyncpg"
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5433
    POSTGRES_DB: str

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"{self.POSTGRES_DRIVER}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    DATA_DIR: Path = BASE_DIR / "data"

    @property
    def EQUIPMENTS_SHP(self) -> Path:
        return (
            self.DATA_DIR / "Equipamientos_Matadepera" / "equipamientos_Matadepera.shp"
        )

    @property
    def STRETCHES_SHP(self) -> Path:
        return self.DATA_DIR / "Tramos_Calles_APie" / "tramo_calles_apie.shp"

    @property
    def TEMPERATURES_SHP(self) -> Path:
        return self.DATA_DIR / "Temperatura_Tramos" / "temp_tramos_matadepera.shp"

    @property
    def SLOPES_SHP(self) -> Path:
        return self.DATA_DIR / "Pendientes_Tramos" / "pendientes_calles_matade.shp"

    @property
    def SHADOWS_SHP(self) -> Path:
        return self.DATA_DIR / "Sombras_Tramos" / "sombras_tramos.shp"


settings = Settings()
