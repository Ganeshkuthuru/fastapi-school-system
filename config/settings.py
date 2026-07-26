from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):

    SECRET_KEY: str
    ALGORITHM: str = "HS256"

    MYSQL_HOST: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_DB: str
    MYSQL_PORT: int = 3306

    model_config = SettingsConfigDict(
        env_file=os.getenv(
            "ENV_FILE",
            ".env"
        )
    )


settings = Settings()