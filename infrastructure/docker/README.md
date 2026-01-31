# HAPI FHIR Docker Setup

Esta carpeta contiene configuraciones de Docker para ejecutar servidores HAPI FHIR localmente.

## 🏥 Configuraciones Disponibles

### 1. Single Instance (Recomendado para comenzar)

**Ubicación**: `hapi-fhir/`

Un solo servidor HAPI FHIR para práctica básica.

```bash
cd hapi-fhir
docker-compose up -d
```

**Acceso**:
- FHIR API: http://localhost:8080/fhir
- Web UI: http://localhost:8080

### 2. Multi-Instance (Para simulaciones avanzadas)

**Ubicación**: `multi-instance/`

Tres servidores HAPI FHIR independientes simulando:
- **Hospital**: Puerto 8080
- **Clínica**: Puerto 8081
- **Laboratorio**: Puerto 8082

```bash
cd multi-instance
docker-compose up -d
```

**Acceso**:
- Hospital: http://localhost:8080/fhir
- Clínica: http://localhost:8081/fhir
- Laboratorio: http://localhost:8082/fhir

---

## 🚀 Inicio Rápido

### Requisitos previos

- Docker Desktop instalado y corriendo
- Mínimo 4GB RAM disponible
- Puertos 8080-8082 libres (según configuración)

### Comandos básicos

```bash
docker-compose up -d
docker-compose ps
docker-compose logs -f hapi-fhir-hospital
docker-compose down
docker-compose down -v
```

---

## 🔧 Verificación

### Test de conectividad

```bash
curl http://localhost:8080/fhir/metadata
```

Respuesta esperada: JSON con `"resourceType": "CapabilityStatement"`

### Crear primer recurso

```bash
curl -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{
    "resourceType": "Patient",
    "name": [{"family": "Test", "given": ["User"]}],
    "gender": "unknown"
  }'
```

---

## 📊 Configuración

### Variables de entorno importantes

| Variable | Descripción | Default |
|----------|-------------|---------|
| `HAPI_FHIR_FHIR_VERSION` | Versión FHIR (R4, R5, etc.) | R4 |
| `HAPI_FHIR_VALIDATION_REQUESTS_ENABLED` | Validar requests | true |
| `HAPI_FHIR_CORS_ALLOWED_ORIGIN` | CORS origins | * |
| `HAPI_FHIR_DEFAULT_PAGE_SIZE` | Tamaño de página | 20 |
| `HAPI_FHIR_MAX_PAGE_SIZE` | Máximo por página | 200 |

Ver `application.yaml` para configuración completa.

---

## 🗄️ Persistencia de Datos

Los datos se almacenan en volúmenes Docker:

```bash
docker volume ls | grep hapi
```

### Backup

```bash
docker exec postgres-hospital pg_dump -U hapi hapi > backup.sql
```

### Restore

```bash
docker exec -i postgres-hospital psql -U hapi hapi < backup.sql
```

### Limpiar datos

```bash
docker-compose down -v
```

---

## 🐛 Troubleshooting

### Problema: HAPI no inicia

```bash
docker logs hapi-fhir-hospital
```

Causas comunes:
- Puerto 8080 ya en uso: cambiar puerto en `docker-compose.yml`
- PostgreSQL no listo: esperar 30-60 segundos
- Memoria insuficiente: aumentar límites de Docker

### Problema: Error de conexión a PostgreSQL

Verificar que PostgreSQL esté corriendo:

```bash
docker ps | grep postgres
docker logs postgres-hospital
```

### Problema: Recursos no se guardan

Verificar permisos de escritura:

```bash
curl -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{"resourceType":"Patient"}' -v
```

Ver respuesta HTTP y `Location` header.

---

## 🔄 Actualizaciones

### Actualizar a nueva versión de HAPI

1. Editar `docker-compose.yml`:
   ```yaml
   image: hapiproject/hapi:v6.10.5  # Cambiar versión
   ```

2. Aplicar cambios:
   ```bash
   docker-compose pull
   docker-compose up -d
   ```

### Ver versiones disponibles

https://hub.docker.com/r/hapiproject/hapi/tags

---

## 📚 Recursos

- [HAPI FHIR Documentation](https://hapifhir.io/)
- [HAPI FHIR Docker Hub](https://hub.docker.com/r/hapiproject/hapi)
- [PostgreSQL Docker Hub](https://hub.docker.com/_/postgres)
