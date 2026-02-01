# 🚀 FHIR API Pipeline - FastAPI Application

API REST con pipeline ETL para gestionar datos FHIR.

## 📋 Características

- ✅ Endpoints CRUD para Pacientes
- ✅ Pipeline ETL (Extract, Transform, Load)
- ✅ Validación FHIR
- ✅ Búsquedas avanzadas
- ✅ Docker ready

## 🚀 Instalación

```bash
pip install -r requirements.txt
```

## 📖 Uso

### Ejecutar localmente
```bash
python -m app.main
```

### Ejecutar con Docker
```bash
docker build -t fhir-api .
docker run -p 8000:8000 fhir-api
```

## 📁 Estructura

```
api-pipeline/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicación FastAPI
│   ├── config.py            # Configuración
│   ├── routers/
│   │   ├── __init__.py
│   │   └── patients.py      # Endpoints de pacientes
│   └── services/
│       ├── __init__.py
│       └── fhir_client.py   # Cliente FHIR
├── requirements.txt
├── Dockerfile
└── README.md
```

## 🔧 Configuración

Crear archivo `.env`:

```
FHIR_SERVER_URL=http://localhost:8080/fhir
FHIR_USERNAME=user
FHIR_PASSWORD=password
DATABASE_URL=sqlite:///./fhir.db
```

## 📚 Endpoints

- `GET /health` - Estado de la aplicación
- `GET /health/db` - Estado de la BD
- `GET /health/fhir` - Estado del servidor FHIR
- `POST /api/v1/patients` - Crear paciente
- `GET /api/v1/patients/{id}` - Obtener paciente
- `GET /api/v1/patients` - Listar pacientes
- `PUT /api/v1/patients/{id}` - Actualizar paciente
- `DELETE /api/v1/patients/{id}` - Eliminar paciente

## 📚 Próximos Pasos

1. Implementar endpoints en `routers/patients.py`
2. Implementar servicios en `services/fhir_client.py`
3. Agregar validación con Pydantic
4. Implementar pipeline ETL
5. Agregar autenticación
6. Agregar pruebas

## 📝 Notas

- Todos los endpoints son stubs listos para implementar
- Usar la guía del proyecto para detalles
- Consultar ejemplos en `examples/payloads/`
