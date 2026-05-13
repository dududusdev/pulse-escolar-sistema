from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = 'sqlite:///./pulse_escolar.db'
    SECRET_KEY: str = 'dev-secret'
    ENVIRONMENT: str = 'development'
    DEMO_MODE: bool = True
    class Config:
        env_file = '.env'

settings = Settings()
