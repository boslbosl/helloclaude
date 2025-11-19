"""Application configuration"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "BDA Studio"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"

    # Database
    DATABASE_URL: str = "sqlite:///./bda_studio.db"

    # LLM Provider
    LLM_PROVIDER: str = "openai"
    OPENAI_API_KEY: str = ""

    # GCP (for Vertex AI)
    GCP_PROJECT_ID: str = ""
    GCP_LOCATION: str = "us-central1"

    # Storage
    UPLOAD_DIR: str = "./uploads"
    MAX_UPLOAD_SIZE: int = 104857600  # 100MB

    # Security
    SECRET_KEY: str = "your_secret_key_here_please_change_in_production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
