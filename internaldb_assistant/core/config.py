import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    oracle_api_base_url: str = "https://mock-oracle-ords-api.com/ords/myworkspace"
    oracle_api_token: str = "mock_token"
    gemini_api_key: str = ""

    class Config:
        env_file = ".env"


settings = Settings()

if settings.gemini_api_key:
    os.environ["GEMINI_API_KEY"] = settings.gemini_api_key
