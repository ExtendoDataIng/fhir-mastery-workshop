# Módulo 0: Setup y Preparación

**Duración**: 1 hora  
**Objetivo**: Configurar entorno completo de desarrollo FHIR

---

## 🎯 Objetivos de Aprendizaje

Al completar este módulo, podrás:

1. ✅ Instalar y ejecutar HAPI FHIR localmente con Docker
2. ✅ (Opcional) Configurar Google Cloud Healthcare API
3. ✅ Configurar entorno Python con dependencias FHIR
4. ✅ Verificar conectividad con servidores FHIR
5. ✅ Ejecutar primer request FHIR exitoso

---

## 📋 Lo Mínimo que Necesitas Saber

### ¿Qué es HAPI FHIR?

**HAPI FHIR** es un servidor FHIR open-source escrito en Java. Es el más popular y utilizado en producción.

**Características**:
- Soporte completo para FHIR R4, R5, DSTU3
- REST API completa
- Validación de recursos contra perfiles
- Web UI integrada para testing
- Escalable y production-ready

**¿Por qué usarlo?**
- Gratis y open source
- Fácil de deployar (Docker)
- Usado en producción por hospitales reales
- Documentación excelente

### ¿Qué es Google Cloud Healthcare API?

Servicio gestionado de Google Cloud para almacenar y procesar datos de salud (FHIR, DICOM, HL7v2).

**Ventajas**:
- Sin mantenimiento de infraestructura
- Integración con BigQuery para analytics
- Cumplimiento HIPAA out-of-the-box
- Escalabilidad automática

**¿Por qué usarlo?**
- Free tier generoso (ideal para aprendizaje)
- Simula entorno de producción real
- Práctica con cloud services

### Arquitectura del curso

```
┌─────────────────────┐
│  Tu máquina local   │
│                     │
│  ┌───────────────┐  │
│  │ Python venv   │  │
│  │ fhir.resources│  │
│  └───────────────┘  │
│                     │
│  ┌───────────────┐  │
│  │   Scripts     │  │────┐
│  │   CLI tools   │  │    │
│  └───────────────┘  │    │
└─────────────────────┘    │
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐   ┌──────────────┐
    │   HAPI   │    │   HAPI   │   │  GCP Health  │
    │  Local   │    │Cloud Run │   │  care API    │
    │  Docker  │    │(opcional)│   │  (opcional)  │
    └──────────┘    └──────────┘   └──────────────┘
     Hospital        Clínica        Laboratorio
```

---

## 🚀 Ejercicio Práctico

### Parte 1: Setup Automático (Recomendado)

Si clonaste el repositorio, ejecuta:

```bash
cd fhir-mastery-workshop
./setup.sh
```

Este script:
1. Verifica requisitos (Python, Docker, Git)
2. Crea branch de training session
3. Configura Python venv
4. Instala dependencias
5. Crea archivo `.env`
6. Inicia HAPI FHIR local
7. Verifica conectividad

Sigue las instrucciones del script.

### Parte 2: Verificación Manual

#### 1. Python y dependencias

```bash
source .venv/bin/activate

python --version

pip list | grep fhir
```

Deberías ver:
```
fhir.resources    7.1.0
fhirclient        4.1.0
```

#### 2. HAPI FHIR Local

```bash
docker ps | grep hapi
```

Output esperado:
```
hapi-fhir-hospital   Up X minutes   0.0.0.0:8080->8080/tcp
```

Test de conectividad:

```bash
curl http://localhost:8080/fhir/metadata | jq '.resourceType'
```

Output esperado:
```
"CapabilityStatement"
```

Si no tienes `jq`:

```bash
curl http://localhost:8080/fhir/metadata
```

Verifica manualmente que el JSON contenga `"resourceType": "CapabilityStatement"`.

#### 3. Test desde Python

Crea archivo `test_fhir.py`:

```python
from fhir.resources.patient import Patient
import requests

patient = Patient(
    identifier=[{
        "system": "http://test.org",
        "value": "SETUP-TEST-001"
    }],
    name=[{
        "family": "Setup",
        "given": ["Test"]
    }],
    gender="unknown"
)

response = requests.post(
    "http://localhost:8080/fhir/Patient",
    json=patient.dict(),
    headers={"Content-Type": "application/fhir+json"}
)

print(f"Status: {response.status_code}")
print(f"Location: {response.headers.get('Location')}")

if response.status_code == 201:
    created_patient = response.json()
    print(f"✅ Patient created with ID: {created_patient['id']}")
else:
    print(f"❌ Error: {response.text}")
```

Ejecutar:

```bash
python test_fhir.py
```

Output esperado:
```
Status: 201
Location: http://localhost:8080/fhir/Patient/1/_history/1
✅ Patient created with ID: 1
```

#### 4. HAPI Web UI

Abre navegador:

```
http://localhost:8080
```

Deberías ver interfaz HAPI FHIR. Prueba:

1. Click "Patient" en menú lateral
2. Click "Search"
3. Deberías ver el Patient "Setup Test" creado

### Parte 3: Setup de GCP Healthcare API (Opcional)

⏩ **Puedes omitir esto ahora y volver después si prefieres.**

Sigue guía completa: [docs/setup/gcp-healthcare-api.md](../setup/gcp-healthcare-api.md)

Pasos resumidos:

```bash
export PROJECT_ID="fhir-workshop-$(whoami)"

gcloud projects create $PROJECT_ID --set-as-default

gcloud services enable healthcare.googleapis.com

gcloud auth application-default login

gcloud healthcare datasets create fhir-workshop-dataset \
  --location=us-central1

gcloud healthcare fhir-stores create hospital-fhir-store \
  --dataset=fhir-workshop-dataset \
  --location=us-central1 \
  --version=R4
```

Test:

```bash
export BASE_URL="https://healthcare.googleapis.com/v1/projects/$PROJECT_ID/locations/us-central1/datasets/fhir-workshop-dataset/fhirStores/hospital-fhir-store/fhir"

curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "${BASE_URL}/metadata" | jq '.resourceType'
```

Output esperado:
```
"CapabilityStatement"
```

### Parte 4: Script de Verificación Completo

El repositorio incluye un script completo de verificación:

```bash
python examples/scripts/00-test-connection.py
```

Este script verifica:
- ✅ HAPI Local
- ✅ GCP Healthcare API (si está configurado)
- ✅ Python FHIR libraries
- ✅ Conectividad y autenticación

---

## ⚠️ Errores Comunes

### Error: "Port 8080 already in use"

**Causa**: Otro proceso usa el puerto 8080.

**Solución**:

```bash
lsof -i :8080
kill -9 <PID>
```

O cambiar puerto en `infrastructure/docker/hapi-fhir/docker-compose.yml`:

```yaml
ports:
  - "9090:8080"
```

### Error: "Docker daemon not running"

**Causa**: Docker Desktop no está iniciado.

**Solución**: Inicia Docker Desktop y espera a que esté completamente cargado.

### Error: "HAPI takes too long to start"

**Causa**: PostgreSQL no está listo o memoria insuficiente.

**Solución**:

```bash
docker logs hapi-fhir-hospital

docker logs hapi-postgres
```

Verificar errores. Si es memoria, aumentar en Docker Desktop Settings > Resources > Memory (mínimo 4GB).

### Error: "fhir.resources module not found"

**Causa**: Virtual environment no activado o dependencias no instaladas.

**Solución**:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Error: "GCP authentication failed"

**Causa**: No ejecutaste `gcloud auth application-default login`.

**Solución**:

```bash
gcloud auth application-default login
gcloud auth application-default print-access-token
```

### Error: "Permission denied" en GCP

**Causa**: Usuario sin permisos en FHIR store.

**Solución**:

```bash
gcloud healthcare fhir-stores add-iam-policy-binding hospital-fhir-store \
  --dataset=fhir-workshop-dataset \
  --location=us-central1 \
  --member="user:tu-email@gmail.com" \
  --role="roles/healthcare.fhirResourceEditor"
```

---

## ✅ Criterios de Finalización

Has completado este módulo cuando:

- [ ] HAPI FHIR local responde a `http://localhost:8080/fhir/metadata`
- [ ] Python virtual environment activado con `fhir.resources` instalado
- [ ] Creaste exitosamente un Patient desde Python
- [ ] Accediste a HAPI Web UI y viste el Patient creado
- [ ] Ejecutaste `examples/scripts/00-test-connection.py` sin errores
- [ ] (Opcional) GCP Healthcare API configurado y respondiendo
- [ ] Archivo `.env` tiene configuraciones correctas
- [ ] Entiendes la diferencia entre HAPI local y GCP Healthcare API

---

## 🎓 Conocimiento Adquirido

Ahora sabes:

1. **Qué es HAPI FHIR** y por qué es el servidor más usado
2. **Cómo deployar HAPI** localmente con Docker
3. **Cómo usar GCP Healthcare API** (si completaste parte opcional)
4. **Estructura básica de request FHIR**: POST con JSON
5. **Cómo verificar conectividad** con capability statement
6. **Diferencia entre entornos**: local (desarrollo) vs cloud (producción)

---

## 📚 Próximos Pasos

1. **Revisar configuración**:
   - [ ] `.env` tiene todos los valores correctos
   - [ ] HAPI FHIR corre sin errores en logs
   - [ ] Python imports funcionan

2. **Explorar HAPI Web UI**:
   - Familiarízate con interfaz
   - Intenta crear recursos manualmente
   - Explora capability statement

3. **Comenzar Módulo 1**:
   - [Interoperabilidad en Salud](01-interoperability.md)
   - Entender el problema que FHIR resuelve

---

## 🔗 Referencias

- [HAPI FHIR Quick Start](https://hapifhir.io/hapi-fhir/docs/getting_started/introduction.html)
- [GCP Healthcare API Quickstart](https://cloud.google.com/healthcare-api/docs/quickstart)
- [FHIR R4 Specification](http://hl7.org/fhir/R4/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

---

## 💡 Tips

- **Guarda el archivo `.env`** en lugar seguro, lo necesitarás en cada sesión
- **No commitees `.env`** a Git (ya está en `.gitignore`)
- **Usa aliases** para comandos frecuentes:
  ```bash
  alias fhir-logs="docker logs -f hapi-fhir-hospital"
  alias fhir-restart="docker-compose -f infrastructure/docker/hapi-fhir/docker-compose.yml restart"
  ```
- **Activa auto-completion** de gcloud:
  ```bash
  gcloud completion bash >> ~/.bashrc
  source ~/.bashrc
  ```

---

**🎉 ¡Felicidades! Setup completado.**

Continúa con: [Módulo 1 - Interoperabilidad en Salud](01-interoperability.md)
