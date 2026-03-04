import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Oracle REST API settings (optional if using direct DB connection)
    oracle_api_base_url: str = "https://mock-oracle-ords-api.com/ords/myworkspace"
    oracle_api_token: str = "mock_token"

    # Oracle Database Direct Connection settings
    oracle_db_user: str = "system"
    oracle_db_password: str = "oracle"
    oracle_db_dsn: str = "localhost:1521/xe"

    # LLM Settings
    gemini_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

if settings.gemini_api_key:
    os.environ["GEMINI_API_KEY"] = settings.gemini_api_key
