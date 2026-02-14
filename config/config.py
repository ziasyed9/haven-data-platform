"""
Configuration module for the ETL pipeline.

This module centralizes all configuration settings.
     Instead of scattering os.getenv() calls throughout the code,
     we load everything once here and provide a clean interface.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file into os.environ
# This reads the .env file and makes the variables available
load_dotenv()


class Config:
    """
    Central configuration class for the application.
    
    This class reads all settings from environment variables
    and provides sensible defaults if they're not set.
    """
    
    # Database Configuration
    # These settings control how we connect to PostgreSQL
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", "5432"))
    DB_NAME: str = os.getenv("DB_NAME", "real_estate_db")
    DB_USER: str = os.getenv("DB_USER", "postgres")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    
    @property
    def database_url(self) -> str:
        """
        Generate PostgreSQL connection string.
        
        This builds the full database URL in the format:
             postgresql://user:password@host:port/database
             Used by psycopg2 and SQLAlchemy for connections.
        """
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    # Pipeline Configuration
    # These control how the ETL pipeline behaves
    BATCH_SIZE: int = int(os.getenv("BATCH_SIZE", "1000"))  # Records per batch
    MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", "3"))   # Retry attempts for failed operations
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")         # Logging verbosity
    
    # Environment
    # Distinguishes between dev/staging/prod environments
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    @classmethod
    def is_production(cls) -> bool:
        """
        Check if running in production environment.
        
        Useful for enabling/disabling features based on environment.
             For example, stricter validation in prod, verbose logging in dev.
        """
        return cls.ENVIRONMENT.lower() == "production"
    
    @classmethod
    def is_development(cls) -> bool:
        """Check if running in development environment."""
        return cls.ENVIRONMENT.lower() == "development"


# Create a single instance that will be imported everywhere
# This is the Singleton pattern - one config object for the whole app
config = Config()
