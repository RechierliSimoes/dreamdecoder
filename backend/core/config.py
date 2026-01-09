"""
Configuration settings for DreamDecoder Backend
Uses pydantic-settings for environment variable management
"""
from typing import List, Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )
    
    # Application
    APP_NAME: str = "DreamDecoder"
    ENVIRONMENT: str = Field(default="development", alias="ENV")
    DEBUG: bool = Field(default=True)
    HOST: str = Field(default="0.0.0.0")
    PORT: int = Field(default=8000)
    
    # Security
    SECRET_KEY: str = Field(
        default="change-this-in-production-use-openssl-rand-hex-32"
    )
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # CORS
    CORS_ORIGINS: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:5173"]
    )
    
    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    # Database
    DATABASE_URL: str = Field(default="sqlite+aiosqlite:///./dreamdecoder.db")
    DB_ECHO: bool = Field(default=False)
    
    # Redis (optional, for caching and task queue)
    REDIS_URL: Optional[str] = Field(default=None)
    
    # AI APIs
    ANTHROPIC_API_KEY: Optional[str] = Field(default=None)
    OPENAI_API_KEY: Optional[str] = Field(default=None)
    
    # File Storage
    UPLOAD_DIR: str = Field(default="./uploads")
    MAX_UPLOAD_SIZE: int = Field(default=10 * 1024 * 1024)  # 10MB
    
    # EEG Settings
    EEG_SAMPLE_RATE: int = Field(default=256)  # Hz
    EEG_BUFFER_SIZE: int = Field(default=1000)  # samples
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO")
    LOG_FILE: str = Field(default="logs/dreamdecoder.log")
    
    # Monitoring
    SENTRY_DSN: Optional[str] = Field(default=None)
    
    @property
    def is_production(self) -> bool:
        """Check if running in production"""
        return self.ENVIRONMENT.lower() == "production"
    
    @property
    def is_development(self) -> bool:
        """Check if running in development"""
        return self.ENVIRONMENT.lower() == "development"
    
    def model_dump(self, **kwargs) -> dict:
        """Override to hide sensitive values"""
        data = super().model_dump(**kwargs)
        # Hide sensitive keys
        sensitive_keys = [
            "SECRET_KEY",
            "ANTHROPIC_API_KEY",
            "OPENAI_API_KEY",
            "SENTRY_DSN",
        ]
        for key in sensitive_keys:
            if key in data and data[key]:
                data[key] = "***HIDDEN***"
        return data


# Create global settings instance
settings = Settings()
