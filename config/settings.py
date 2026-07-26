from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"

    # 数据库
    MYSQL_HOST: str
    MYSQL_USER: str
    MYSQL_PASSWORD: str
    MYSQL_DB: str
    MYSQL_PORT: int = 3306

    model_config = SettingsConfigDict(
        env_file=".env"
    )


settings = Settings()