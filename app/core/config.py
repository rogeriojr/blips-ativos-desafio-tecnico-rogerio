from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongodb_url: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "leads_db"
    dummyjson_api_url: str = "https://dummyjson.com"
    api_timeout: int = 10

    class Config:
        env_file = ".env"


settings = Settings()
