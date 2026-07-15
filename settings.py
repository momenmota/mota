from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str = "JusticeOS"

    APP_VERSION: str = "1.0.0"

    DEBUG: bool = True

    HOST: str = "127.0.0.1"

    PORT: int = 8000

    DATABASE_URL: str = "sqlite:///justice.db"

    LOG_LEVEL: str = "INFO"

    AI_PROVIDER: str = "openai"

    AI_MODEL: str = "gpt-5.5"

    class Config:
        env_file = ".env"


settings = Settings()