import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Oracle REST API settings (optional)
    oracle_api_base_url: str = "https://mock-oracle-ords-api.com/ords/myworkspace"
    oracle_api_token: str = "mock_token"

    # Bridge API configuration (GCP Production)
    # Apuntando a la Bridge API desplegada en Cloud Run
    bridge_api_url: str = "https://hacienda-bridge-api-64722344063.us-central1.run.app"
    oracle_data_source: str = "real"

    # Oracle Database Direct Connection settings (Fallback)
    oracle_db_user: str = "hacienda_user"
    oracle_db_password: str = "hacienda_pass_123"
    oracle_db_dsn: str = "10.128.0.21:5432/hacienda_db"

    # LLM Settings
    gemini_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

if settings.gemini_api_key:
    os.environ["GEMINI_API_KEY"] = settings.gemini_api_key
