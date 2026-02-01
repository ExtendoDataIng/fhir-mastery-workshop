"""Configuración de la aplicación FastAPI"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Configuración de la aplicación"""
    
    # Aplicación
    app_name: str = "FHIR API Pipeline"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # Servidor
    host: str = "0.0.0.0"
    port: int = 8000
    
    # FHIR
    fhir_server_url: str = "http://localhost:8080/fhir"
    fhir_username: Optional[str] = None
    fhir_password: Optional[str] = None
    
    # Base de datos
    database_url: str = "sqlite:///./fhir.db"
    
    # CORS
    cors_origins: list = ["*"]
    cors_credentials: bool = True
    cors_methods: list = ["*"]
    cors_headers: list = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
