from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Lab 4"
    DATABASE_URL: str

    class Config:
        env_file = ".env"

settings = Settings()