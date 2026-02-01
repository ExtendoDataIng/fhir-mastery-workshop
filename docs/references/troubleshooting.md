# 🔧 Guía de Troubleshooting FHIR

**Solución de problemas comunes**

---

## 🐳 Problemas con HAPI Docker

### Contenedor no inicia

```bash
# Verificar logs
docker logs hapi-fhir

# Solución: Aumentar memoria
docker run -m 2g hapiproject/hapi:latest

# Solución: Esperar a que inicie
docker run --health-cmd='curl -f http://localhost:8080/fhir/metadata || exit 1' \
  --health-interval=10s \
  --health-timeout=5s \
  --health-retries=5 \
  hapiproject/hapi:latest
```

### Puerto ya en uso

```bash
# Encontrar proceso usando puerto 8080
lsof -i :8080

# Matar proceso
kill -9 <PID>

# O usar puerto diferente
docker run -p 9090:8080 hapiproject/hapi:latest
```

### Base de datos corrupta

```bash
# Limpiar volumen
docker volume rm hapi-fhir-data

# Reiniciar contenedor
docker-compose down
docker-compose up
```

---

## ☁️ Problemas con GCP Healthcare API

### Autenticación fallida

```python
# Verificar credenciales
from google.auth import default

try:
    credentials, project = default()
    print(f"Proyecto: {project}")
    print(f"Token: {credentials.token[:20]}...")
except Exception as e:
    print(f"Error: {e}")
```

### Permisos insuficientes

```bash
# Verificar permisos
gcloud projects get-iam-policy PROJECT_ID \
  --flatten="bindings[].members" \
  --filter="bindings.members:serviceAccount:*"

# Agregar rol
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=serviceAccount:SERVICE_ACCOUNT \
  --role=roles/healthcare.fhirResourceEditor
```

### FHIR Store no encontrado

```python
# Verificar URL
project = "my-project"
location = "us-central1"
dataset = "my-dataset"
fhir_store = "my-fhir-store"

url = f"https://healthcare.googleapis.com/v1/projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir"

# Listar FHIR stores
gcloud healthcare fhir-stores list \
  --dataset=DATASET \
  --location=LOCATION
```

---

## 🐍 Problemas con Cliente Python

### ImportError: No module named 'fhir'

```bash
# Instalar librería
pip install fhir.resources

# Verificar instalación
python -c "from fhir.resources.patient import Patient; print('OK')"
```

### AttributeError: 'Patient' object has no attribute 'name'

```python
# ❌ Incorrecto
patient.name = "Juan García"

# ✅ Correcto
from fhir.resources.humanname import HumanName
patient.name = [HumanName(family="García", given=["Juan"])]
```

### TypeError: __init__() got an unexpected keyword argument

```python
# ❌ Incorrecto (parámetro no existe)
patient = Patient(full_name="Juan García")

# ✅ Correcto
patient = Patient(name=[HumanName(family="García", given=["Juan"])])
```

### ConnectionError: Failed to establish connection

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configurar reintentos
session = requests.Session()
retry = Retry(total=3, backoff_factor=0.5)
adapter = HTTPAdapter(max_retries=retry)
session.mount('http://', adapter)
session.mount('https://', adapter)

response = session.get(url)
```

---

## 🔍 Técnicas de Debugging

### 1. Habilitar Logging Detallado

```python
import logging

# Configurar logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Habilitar logging de requests
logging.getLogger('urllib3').setLevel(logging.DEBUG)
```

### 2. Inspeccionar Solicitud HTTP

```python
import requests
from requests.auth import HTTPBasicAuth

# Crear sesión con logging
import http.client as http_client
http_client.HTTPConnection.debuglevel = 1

response = requests.get(url, auth=HTTPBasicAuth('user', 'pass'))
```

### 3. Validar JSON

```python
import json

try:
    data = json.loads(response.text)
    print(json.dumps(data, indent=2))
except json.JSONDecodeError as e:
    print(f"JSON inválido: {e}")
    print(f"Respuesta: {response.text[:500]}")
```

### 4. Verificar Recurso FHIR

```python
from fhir.resources.patient import Patient

try:
    patient = Patient(**response.json())
    print(f"Recurso válido: {patient.id}")
except Exception as e:
    print(f"Recurso inválido: {e}")
```

---

## 📋 Comandos Útiles

### Verificar Servidor FHIR

```bash
# Health check
curl http://localhost:8080/fhir/metadata

# Contar pacientes
curl "http://localhost:8080/fhir/Patient?_summary=count"

# Buscar paciente específico
curl "http://localhost:8080/fhir/Patient/patient-001"
```

### Debugging con curl

```bash
# Ver headers de respuesta
curl -i http://localhost:8080/fhir/Patient

# Ver solicitud completa
curl -v http://localhost:8080/fhir/Patient

# POST con datos
curl -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d @patient.json

# Con autenticación
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:8080/fhir/Patient
```

### Verificar Docker

```bash
# Ver contenedores corriendo
docker ps

# Ver logs
docker logs CONTAINER_ID

# Ejecutar comando en contenedor
docker exec CONTAINER_ID curl http://localhost:8080/fhir/metadata

# Inspeccionar contenedor
docker inspect CONTAINER_ID
```

---

## ⚡ Soluciones Rápidas

| Problema | Solución |
|----------|----------|
| Servidor no responde | Reiniciar: `docker restart hapi-fhir` |
| Puerto en uso | Cambiar puerto: `-p 9090:8080` |
| Memoria insuficiente | Aumentar: `-m 2g` |
| Autenticación fallida | Verificar token: `gcloud auth application-default print-access-token` |
| Recurso no encontrado | Verificar ID: `curl http://localhost:8080/fhir/Patient/ID` |
| JSON inválido | Validar: `python -m json.tool file.json` |
| Librería no encontrada | Instalar: `pip install fhir.resources` |
| Conexión rechazada | Verificar servidor: `curl http://localhost:8080/fhir/metadata` |

---

**Última actualización:** 31 de enero de 2024
