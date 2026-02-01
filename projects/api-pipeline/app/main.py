"""FastAPI Application - FHIR API Pipeline"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import patients

# Crear aplicación FastAPI
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=settings.cors_credentials,
    allow_methods=settings.cors_methods,
    allow_headers=settings.cors_headers,
)

# Incluir routers
app.include_router(patients.router, prefix="/api/v1", tags=["patients"])


@app.get("/health")
async def health_check():
    """
    Verificar estado de la aplicación
    """
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version
    }


@app.get("/health/db")
async def health_check_db():
    """
    Verificar estado de la base de datos
    """
    # TODO: Implementar verificación de BD
    return {"status": "connected", "database": settings.database_url}


@app.get("/health/fhir")
async def health_check_fhir():
    """
    Verificar estado del servidor FHIR
    """
    # TODO: Implementar verificación de servidor FHIR
    return {"status": "connected", "server": settings.fhir_server_url}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.host, port=settings.port)
