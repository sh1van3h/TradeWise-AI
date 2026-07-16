from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "TradeWise AI"
    DATABASE_URL: str = "postgresql://postgres:password@localhost/tradewise"


    class Config:
        env_file = ".env"


settings = Settings()