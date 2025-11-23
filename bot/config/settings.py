from pathlib import Path

from pydantic_settings import BaseSettings


class BotSettings(BaseSettings):
    API_TOKEN: str


class DataBaseSettings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: str
    POSTGRES_DATABASE: str
    DB_ECHO_LOG: bool = False

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@"
            f"{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DATABASE}"
        )


database_settings = DataBaseSettings()

bot_settings = BotSettings()

BASE_DIR = Path(__file__).resolve().parent.parent.parent