from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://sudarshanchaudhary@localhost:5432/ragdb"
    SECRET_KEY: str = "supersecret"


settings = Settings()
