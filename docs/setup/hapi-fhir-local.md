# Setup: HAPI FHIR Local (Docker)

**Duración estimada**: 15 minutos

---

## 📋 Objetivo

Instalar y configurar HAPI FHIR Server localmente usando Docker para tener un servidor FHIR R4 funcional de desarrollo.

---

## ✅ Requisitos Previos

- [x] Docker Desktop instalado ([Descargar](https://www.docker.com/products/docker-desktop))
- [x] Docker Compose disponible (incluido en Docker Desktop)
- [x] Mínimo 4GB RAM disponible
- [x] Puerto 8080 libre (o modificar configuración)

---

## 🚀 Instalación

### Opción 1: Usando el script de setup (Recomendado)

Si ejecutaste el script `setup.sh` del repositorio, HAPI FHIR ya debería estar corriendo.

Verificar:

```bash
docker ps | grep hapi-fhir-hospital
```

Si está corriendo, salta a la sección **Verificación**.

### Opción 2: Manual

#### Paso 1: Navegar al directorio

```bash
cd infrastructure/docker/hapi-fhir
```

#### Paso 2: Revisar configuración

Ver `docker-compose.yml` y `application.yaml` para configuración detallada.

Puertos:
- **8080**: FHIR API y Web UI

Variables importantes:
- `HAPI_FHIR_FHIR_VERSION`: R4
- `HAPI_FHIR_VALIDATION_REQUESTS_ENABLED`: true

#### Paso 3: Iniciar servicios

```bash
docker-compose up -d
```

Output esperado:
```
Creating network "hapi-fhir_fhir-network" ... done
Creating hapi-postgres ... done
Creating hapi-fhir-hospital ... done
```

#### Paso 4: Esperar inicialización

HAPI FHIR tarda ~30-60 segundos en iniciar completamente.

Monitorear logs:

```bash
docker-compose logs -f hapi-fhir-hospital
```

Buscar línea:
```
Started Application in X.XXX seconds
```

Presiona `Ctrl+C` para salir de los logs.

---

## 🔍 Verificación

### Test 1: Capability Statement

```bash
curl http://localhost:8080/fhir/metadata
```

**Resultado esperado**: JSON grande con:

```json
{
  "resourceType": "CapabilityStatement",
  "status": "active",
  "fhirVersion": "4.0.1",
  "format": ["application/fhir+json", "application/fhir+xml"],
  ...
}
```

✅ Si recibes JSON → **HAPI FHIR está funcionando**

### Test 2: Web UI

Abre en navegador:

```
http://localhost:8080
```

Deberías ver la interfaz web de HAPI FHIR con:
- Formulario de búsqueda
- Links a "Server Conformance"
- Pestañas para diferentes recursos

### Test 3: Crear un Patient

```bash
curl -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{
    "resourceType": "Patient",
    "identifier": [{
      "system": "http://hospital.example.org/patients",
      "value": "TEST-001"
    }],
    "name": [{
      "family": "Prueba",
      "given": ["Usuario"]
    }],
    "gender": "unknown",
    "birthDate": "2000-01-01"
  }'
```

**Resultado esperado**: 

- HTTP 201 Created
- Header `Location: http://localhost:8080/fhir/Patient/1/_history/1`
- Body: JSON con el Patient creado incluyendo `id` asignado

### Test 4: Leer el Patient creado

Toma el `id` del paso anterior (probablemente "1"):

```bash
curl http://localhost:8080/fhir/Patient/1
```

**Resultado esperado**: JSON con el Patient creado.

### Test 5: Buscar Patients

```bash
curl http://localhost:8080/fhir/Patient
```

**Resultado esperado**: Bundle con:

```json
{
  "resourceType": "Bundle",
  "type": "searchset",
  "total": 1,
  "entry": [
    {
      "resource": {
        "resourceType": "Patient",
        "id": "1",
        ...
      }
    }
  ]
}
```

---

## 🔧 Configuración Avanzada

### Cambiar puerto

Editar `docker-compose.yml`:

```yaml
services:
  hapi-fhir-hospital:
    ports:
      - "9090:8080"  # Cambiar 8080 a 9090
```

Luego:

```bash
docker-compose down
docker-compose up -d
```

Acceso: `http://localhost:9090/fhir`

### Habilitar más logging

Editar `application.yaml`:

```yaml
spring:
  jpa:
    properties:
      hibernate.show_sql: true
      hibernate.format_sql: true
```

Reiniciar:

```bash
docker-compose restart hapi-fhir-hospital
```

### Configurar memoria

Editar `docker-compose.yml`:

```yaml
services:
  hapi-fhir-hospital:
    environment:
      JAVA_OPTS: "-Xms512m -Xmx2g"
```

---

## 🗄️ Gestión de Datos

### Ver volúmenes

```bash
docker volume ls | grep hapi
```

Output:
```
hapi-fhir_hapi-data
hapi-fhir_postgres-data
```

### Backup de base de datos

```bash
docker exec hapi-postgres pg_dump -U hapi hapi > backup-$(date +%Y%m%d).sql
```

### Restore de backup

```bash
cat backup-20260131.sql | docker exec -i hapi-postgres psql -U hapi hapi
```

### Limpiar todos los datos

⚠️ **CUIDADO**: Esto borra TODOS los recursos.

```bash
docker-compose down -v
docker-compose up -d
```

---

## 🐛 Troubleshooting

### Problema: Puerto 8080 ya en uso

**Síntoma**:
```
Error starting userland proxy: listen tcp4 0.0.0.0:8080: bind: address already in use
```

**Solución**:

1. Identificar qué usa el puerto:
   ```bash
   lsof -i :8080  # macOS/Linux
   netstat -ano | findstr :8080  # Windows
   ```

2. Detener el proceso o cambiar puerto en `docker-compose.yml`

### Problema: HAPI no inicia después de 2 minutos

**Diagnóstico**:

```bash
docker logs hapi-fhir-hospital --tail 100
```

**Causas comunes**:

1. **PostgreSQL no listo**: Esperar 30 segundos más
2. **Error de conexión DB**: Verificar logs de postgres:
   ```bash
   docker logs hapi-postgres
   ```
3. **Memoria insuficiente**: Aumentar RAM en Docker Desktop (Settings > Resources)

### Problema: Errores al crear recursos

**Síntoma**: HTTP 400 o 422

**Diagnóstico**:

1. Verificar validación está habilitada:
   ```bash
   curl http://localhost:8080/fhir/metadata | grep -i validation
   ```

2. Usar `$validate` para diagnosticar:
   ```bash
   curl -X POST http://localhost:8080/fhir/Patient/$validate \
     -H "Content-Type: application/fhir+json" \
     -d '{"resourceType": "Patient"}'
   ```

### Problema: Performance lenta

**Soluciones**:

1. Aumentar `hibernate.jdbc.batch_size` en `application.yaml`
2. Aumentar memoria Java (ver Configuración Avanzada)
3. Deshabilitar `show_sql` si está habilitado

---

## 🔄 Comandos Útiles

```bash
docker-compose ps
docker-compose logs -f
docker-compose restart hapi-fhir-hospital
docker-compose down
docker-compose down -v
docker-compose pull
docker exec -it hapi-fhir-hospital bash
docker exec -it hapi-postgres psql -U hapi
```

---

## ✅ Checklist de Finalización

- [ ] HAPI FHIR responde en http://localhost:8080/fhir/metadata
- [ ] Web UI accesible en http://localhost:8080
- [ ] Puedo crear un Patient con POST
- [ ] Puedo leer el Patient con GET
- [ ] Puedo buscar Patients
- [ ] Entiendo cómo ver logs con `docker logs`
- [ ] Sé cómo detener/iniciar con `docker-compose`

---

## 📚 Próximos Pasos

1. Completar setup de GCP Healthcare API (opcional): [gcp-healthcare-api.md](gcp-healthcare-api.md)
2. Comenzar Módulo 1: [Interoperabilidad en Salud](../modules/01-interoperability.md)
3. Ejecutar script de test: `python examples/scripts/00-test-connection.py`

---

## 📖 Referencias

- [HAPI FHIR Documentation](https://hapifhir.io/hapi-fhir/docs/)
- [HAPI FHIR Docker Images](https://hub.docker.com/r/hapiproject/hapi)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
