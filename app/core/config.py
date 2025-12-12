from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    APP_TTL_MINUTES: int = 24

    class Config:
        env_file = ".env"

settings = Settings()