# 🚀 Proyecto 2: API REST + Pipeline de Ingesta

**Duración:** 6 horas  
**Nivel:** Avanzado  
**Objetivo:** Construir un servicio FastAPI con pipeline ETL para ingesta de datos FHIR

---

## 📋 Descripción del Proyecto

Desarrollarás un servicio REST completo con FastAPI que incluye:
- API REST para operaciones FHIR
- Pipeline ETL para transformación de datos
- Almacenamiento en caché
- Estadísticas y reportes
- Dockerización completa

### Competencias que Desarrollarás

- ✅ Desarrollo de APIs con FastAPI
- ✅ Arquitectura de pipelines ETL
- ✅ Patrones de diseño (Factory, Strategy)
- ✅ Manejo de bases de datos
- ✅ Dockerización de aplicaciones
- ✅ Testing de APIs

---

## 🏗️ Arquitectura del Proyecto

```
fhir-api/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Aplicación FastAPI
│   ├── config.py               # Configuración
│   ├── models.py               # Modelos Pydantic
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── patients.py         # Endpoints de pacientes
│   │   ├── observations.py     # Endpoints de observaciones
│   │   └── stats.py            # Endpoints de estadísticas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── fhir_service.py     # Servicio FHIR
│   │   ├── cache_service.py    # Servicio de caché
│   │   └── stats_service.py    # Servicio de estadísticas
│   └── dependencies.py         # Inyección de dependencias
├── pipeline/
│   ├── __init__.py
│   ├── extractors.py           # Extractores de datos
│   ├── transformers.py         # Transformadores
│   ├── loaders.py              # Cargadores
│   └── pipeline.py             # Orquestador
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_pipeline.py
│   └── test_services.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## 💻 Implementación Completa

### 1. Configuración (app/config.py)

```python
#!/usr/bin/env python3
"""
Configuración de la aplicación.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Configuración de la aplicación."""

    # API
    api_title: str = "FHIR API"
    api_version: str = "1.0.0"
    debug: bool = False

    # FHIR Server
    fhir_server_url: str = "http://localhost:8080/fhir"

    # Base de datos
    database_url: str = "sqlite:///./fhir.db"

    # Caché
    cache_ttl: int = 3600  # 1 hora

    class Config:
        env_file = ".env"


settings = Settings()
```

### 2. Modelos (app/models.py)

```python
#!/usr/bin/env python3
"""
Modelos Pydantic para validación.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class PatientCreate(BaseModel):
    """Modelo para crear paciente."""

    family_name: str
    given_name: str
    gender: str
    birthdate: str
    mrn: str


class PatientResponse(BaseModel):
    """Modelo de respuesta de paciente."""

    id: str
    family_name: str
    given_name: str
    gender: str
    birthdate: str
    mrn: str


class ObservationCreate(BaseModel):
    """Modelo para crear observación."""

    patient_id: str
    code: str
    value: float
    unit: str
    status: str = "final"


class ObservationResponse(BaseModel):
    """Modelo de respuesta de observación."""

    id: str
    patient_id: str
    code: str
    value: float
    unit: str
    status: str


class StatsResponse(BaseModel):
    """Modelo de respuesta de estadísticas."""

    total_patients: int
    total_observations: int
    average_age: Optional[float] = None
    last_updated: datetime
```

### 3. Servicio FHIR (app/services/fhir_service.py)

```python
#!/usr/bin/env python3
"""
Servicio para operaciones FHIR.
"""

import requests
from typing import Dict, Optional, List
from app.config import settings


class FHIRService:
    """Servicio para interactuar con servidor FHIR."""

    def __init__(self):
        """Inicializar servicio."""
        self.base_url = settings.fhir_server_url
        self.headers = {"Content-Type": "application/fhir+json"}

    def create_patient(self, patient_data: Dict) -> Dict:
        """Crear paciente."""
        url = f"{self.base_url}/Patient"
        response = requests.post(url, json=patient_data, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_patient(self, patient_id: str) -> Dict:
        """Obtener paciente."""
        url = f"{self.base_url}/Patient/{patient_id}"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def search_patients(self, params: Dict) -> Dict:
        """Buscar pacientes."""
        url = f"{self.base_url}/Patient"
        response = requests.get(url, params=params, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def create_observation(self, observation_data: Dict) -> Dict:
        """Crear observación."""
        url = f"{self.base_url}/Observation"
        response = requests.post(url, json=observation_data, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def search_observations(self, params: Dict) -> Dict:
        """Buscar observaciones."""
        url = f"{self.base_url}/Observation"
        response = requests.get(url, params=params, headers=self.headers)
        response.raise_for_status()
        return response.json()
```

### 4. Servicio de Caché (app/services/cache_service.py)

```python
#!/usr/bin/env python3
"""
Servicio de caché en memoria.
"""

from typing import Optional, Dict
from datetime import datetime, timedelta
from app.config import settings


class CacheService:
    """Servicio de caché simple."""

    def __init__(self):
        """Inicializar caché."""
        self.cache: Dict = {}
        self.ttl = settings.cache_ttl

    def get(self, key: str) -> Optional[Dict]:
        """Obtener valor del caché."""
        if key not in self.cache:
            return None

        value, expiry = self.cache[key]
        if datetime.now() > expiry:
            del self.cache[key]
            return None

        return value

    def set(self, key: str, value: Dict) -> None:
        """Establecer valor en caché."""
        expiry = datetime.now() + timedelta(seconds=self.ttl)
        self.cache[key] = (value, expiry)

    def delete(self, key: str) -> None:
        """Eliminar valor del caché."""
        if key in self.cache:
            del self.cache[key]

    def clear(self) -> None:
        """Limpiar caché."""
        self.cache.clear()
```

### 5. Routers - Pacientes (app/routers/patients.py)

```python
#!/usr/bin/env python3
"""
Endpoints para pacientes.
"""

from fastapi import APIRouter, HTTPException, Depends
from app.models import PatientCreate, PatientResponse
from app.services.fhir_service import FHIRService
from app.services.cache_service import CacheService

router = APIRouter(prefix="/patients", tags=["patients"])


def get_fhir_service() -> FHIRService:
    """Obtener servicio FHIR."""
    return FHIRService()


def get_cache_service() -> CacheService:
    """Obtener servicio de caché."""
    return CacheService()


@router.post("/", response_model=PatientResponse)
async def create_patient(
    patient: PatientCreate,
    fhir_service: FHIRService = Depends(get_fhir_service),
    cache_service: CacheService = Depends(get_cache_service),
):
    """Crear un paciente."""
    try:
        patient_data = {
            "resourceType": "Patient",
            "identifier": [
                {
                    "system": "http://hospital.example.com/mrn",
                    "value": patient.mrn,
                }
            ],
            "name": [
                {
                    "use": "official",
                    "family": patient.family_name,
                    "given": [patient.given_name],
                }
            ],
            "gender": patient.gender,
            "birthDate": patient.birthdate,
        }

        result = fhir_service.create_patient(patient_data)
        patient_id = result.get("id")

        # Limpiar caché de búsqueda
        cache_service.delete("patients_search")

        return PatientResponse(
            id=patient_id,
            family_name=patient.family_name,
            given_name=patient.given_name,
            gender=patient.gender,
            birthdate=patient.birthdate,
            mrn=patient.mrn,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{patient_id}", response_model=PatientResponse)
async def get_patient(
    patient_id: str,
    fhir_service: FHIRService = Depends(get_fhir_service),
    cache_service: CacheService = Depends(get_cache_service),
):
    """Obtener un paciente."""
    cache_key = f"patient_{patient_id}"
    cached = cache_service.get(cache_key)
    if cached:
        return cached

    try:
        result = fhir_service.get_patient(patient_id)
        patient_response = PatientResponse(
            id=result.get("id"),
            family_name=result.get("name", [{}])[0].get("family", ""),
            given_name=" ".join(result.get("name", [{}])[0].get("given", [])),
            gender=result.get("gender", ""),
            birthdate=result.get("birthDate", ""),
            mrn=result.get("identifier", [{}])[0].get("value", ""),
        )
        cache_service.set(cache_key, patient_response.dict())
        return patient_response
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/")
async def search_patients(
    name: str = None,
    gender: str = None,
    fhir_service: FHIRService = Depends(get_fhir_service),
    cache_service: CacheService = Depends(get_cache_service),
):
    """Buscar pacientes."""
    cache_key = f"patients_search_{name}_{gender}"
    cached = cache_service.get(cache_key)
    if cached:
        return cached

    try:
        params = {}
        if name:
            params["name"] = name
        if gender:
            params["gender"] = gender

        result = fhir_service.search_patients(params)
        cache_service.set(cache_key, result)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### 6. Routers - Observaciones (app/routers/observations.py)

```python
#!/usr/bin/env python3
"""
Endpoints para observaciones.
"""

from fastapi import APIRouter, HTTPException, Depends
from app.models import ObservationCreate, ObservationResponse
from app.services.fhir_service import FHIRService
from datetime import datetime

router = APIRouter(prefix="/observations", tags=["observations"])


def get_fhir_service() -> FHIRService:
    """Obtener servicio FHIR."""
    return FHIRService()


@router.post("/", response_model=ObservationResponse)
async def create_observation(
    observation: ObservationCreate,
    fhir_service: FHIRService = Depends(get_fhir_service),
):
    """Crear una observación."""
    try:
        observation_data = {
            "resourceType": "Observation",
            "status": observation.status,
            "code": {
                "coding": [
                    {
                        "system": "http://loinc.org",
                        "code": observation.code,
                    }
                ]
            },
            "subject": {"reference": f"Patient/{observation.patient_id}"},
            "effectiveDateTime": datetime.now().isoformat() + "Z",
            "valueQuantity": {
                "value": observation.value,
                "unit": observation.unit,
                "system": "http://unitsofmeasure.org",
            },
        }

        result = fhir_service.create_observation(observation_data)
        observation_id = result.get("id")

        return ObservationResponse(
            id=observation_id,
            patient_id=observation.patient_id,
            code=observation.code,
            value=observation.value,
            unit=observation.unit,
            status=observation.status,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
async def search_observations(
    patient_id: str = None,
    code: str = None,
    fhir_service: FHIRService = Depends(get_fhir_service),
):
    """Buscar observaciones."""
    try:
        params = {}
        if patient_id:
            params["subject"] = f"Patient/{patient_id}"
        if code:
            params["code"] = code

        result = fhir_service.search_observations(params)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

### 7. Routers - Estadísticas (app/routers/stats.py)

```python
#!/usr/bin/env python3
"""
Endpoints para estadísticas.
"""

from fastapi import APIRouter, Depends
from app.models import StatsResponse
from app.services.fhir_service import FHIRService
from datetime import datetime

router = APIRouter(prefix="/stats", tags=["stats"])


def get_fhir_service() -> FHIRService:
    """Obtener servicio FHIR."""
    return FHIRService()


@router.get("/", response_model=StatsResponse)
async def get_stats(
    fhir_service: FHIRService = Depends(get_fhir_service),
):
    """Obtener estadísticas."""
    try:
        # Obtener total de pacientes
        patients_result = fhir_service.search_patients({"_count": 1})
        total_patients = patients_result.get("total", 0)

        # Obtener total de observaciones
        observations_result = fhir_service.search_observations({"_count": 1})
        total_observations = observations_result.get("total", 0)

        return StatsResponse(
            total_patients=total_patients,
            total_observations=total_observations,
            last_updated=datetime.now(),
        )
    except Exception as e:
        return StatsResponse(
            total_patients=0,
            total_observations=0,
            last_updated=datetime.now(),
        )
```

### 8. Aplicación Principal (app/main.py)

```python
#!/usr/bin/env python3
"""
Aplicación FastAPI principal.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import patients, observations, stats

# Crear aplicación
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    debug=settings.debug,
)

# Agregar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(patients.router)
app.include_router(observations.router)
app.include_router(stats.router)


@app.get("/")
async def root():
    """Endpoint raíz."""
    return {
        "message": "FHIR API",
        "version": settings.api_version,
        "docs": "/docs",
    }


@app.get("/health")
async def health():
    """Health check."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### 9. Pipeline ETL (pipeline/pipeline.py)

```python
#!/usr/bin/env python3
"""
Pipeline ETL para ingesta de datos.
"""

from typing import List, Dict
from pipeline.extractors import CSVExtractor
from pipeline.transformers import PatientTransformer, ObservationTransformer
from pipeline.loaders import FHIRLoader


class ETLPipeline:
    """Pipeline ETL para FHIR."""

    def __init__(self):
        """Inicializar pipeline."""
        self.extractor = CSVExtractor()
        self.patient_transformer = PatientTransformer()
        self.observation_transformer = ObservationTransformer()
        self.loader = FHIRLoader()

    def run_patients(self, csv_file: str) -> Dict:
        """Ejecutar pipeline para pacientes."""
        # Extract
        data = self.extractor.extract(csv_file)

        # Transform
        resources = [self.patient_transformer.transform(row) for row in data]

        # Load
        results = self.loader.load_patients(resources)

        return {
            "total": len(resources),
            "created": results.get("created", 0),
            "failed": results.get("failed", 0),
        }

    def run_observations(self, csv_file: str) -> Dict:
        """Ejecutar pipeline para observaciones."""
        # Extract
        data = self.extractor.extract(csv_file)

        # Transform
        resources = [self.observation_transformer.transform(row) for row in data]

        # Load
        results = self.loader.load_observations(resources)

        return {
            "total": len(resources),
            "created": results.get("created", 0),
            "failed": results.get("failed", 0),
        }
```

---

## 🐳 Docker Compose (docker-compose.yml)

```yaml
version: '3.8'

services:
  hapi-fhir:
    image: hapiproject/hapi:latest
    ports:
      - "8080:8080"
    environment:
      SPRING_DATASOURCE_URL: jdbc:h2:mem:test
      SPRING_DATASOURCE_DRIVERCLASSNAME: org.h2.Driver
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8080/fhir/metadata"]
      interval: 10s
      timeout: 5s
      retries: 5

  fhir-api:
    build: .
    ports:
      - "8000:8000"
    environment:
      FHIR_SERVER_URL: http://hapi-fhir:8080/fhir
      DATABASE_URL: sqlite:///./fhir.db
    depends_on:
      hapi-fhir:
        condition: service_healthy
    volumes:
      - ./app:/app/app
      - ./pipeline:/app/pipeline
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 📝 Ejemplos de Uso (curl)

### Crear Paciente

```bash
curl -X POST http://localhost:8000/patients/ \
  -H "Content-Type: application/json" \
  -d '{
    "family_name": "García",
    "given_name": "Juan",
    "gender": "male",
    "birthdate": "1980-05-15",
    "mrn": "MRN123456"
  }'
```

### Obtener Paciente

```bash
curl http://localhost:8000/patients/patient-001
```

### Buscar Pacientes

```bash
curl "http://localhost:8000/patients/?name=García&gender=male"
```

### Crear Observación

```bash
curl -X POST http://localhost:8000/observations/ \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "patient-001",
    "code": "2345-7",
    "value": 95,
    "unit": "mg/dL"
  }'
```

### Obtener Estadísticas

```bash
curl http://localhost:8000/stats/
```

### Health Check

```bash
curl http://localhost:8000/health
```

---

## 🧪 Testing

```bash
# Instalar pytest
pip install pytest pytest-asyncio httpx

# Ejecutar tests
pytest tests/

# Con cobertura
pytest --cov=app tests/
```

---

## 📦 requirements.txt

```
fastapi==0.104.1
uvicorn==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0
requests==2.31.0
python-dotenv==1.0.0
fhir.resources==7.0.0
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2
```

---

## 🚀 Ejecución

```bash
# Con Docker Compose
docker-compose up

# Sin Docker (requiere HAPI FHIR corriendo)
pip install -r requirements.txt
uvicorn app.main:app --reload

# Acceder a documentación
http://localhost:8000/docs
```

---

**¡Felicidades! Has completado el Proyecto 2: API REST + Pipeline de Ingesta.** 🎉
