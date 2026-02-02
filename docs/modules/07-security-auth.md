# 📚 Módulo 7: Seguridad y Autenticación

**⏱️ Duración:** 2 horas  
**📊 Nivel:** Avanzado  
**🎯 Enfoque:** Proteger implementaciones FHIR con autenticación y autorización

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender SMART on FHIR
- ✅ Implementar OAuth 2.0 para FHIR
- ✅ Autenticar con Google Cloud Healthcare API
- ✅ Usar AuditEvent para auditoría
- ✅ Implementar control de acceso basado en roles (RBAC)
- ✅ Proteger datos sensibles
- ✅ Cumplir con regulaciones (HIPAA, GDPR)

---

## 🔐 SMART on FHIR

SMART on FHIR es un estándar abierto que permite aplicaciones de terceros acceder a datos FHIR de forma segura.

### Flujo de Autenticación SMART

```
┌─────────────┐
│  Aplicación │
│   Cliente   │
└──────┬──────┘
       │
       │ 1. Redirige a servidor de autorización
       ▼
┌──────────────────────┐
│ Servidor de          │
│ Autorización (OAuth) │
└──────┬───────────────┘
       │
       │ 2. Usuario inicia sesión
       │ 3. Autoriza acceso
       │
       │ 4. Retorna código de autorización
       ▼
┌─────────────┐
│  Aplicación │
│   Cliente   │
└──────┬──────┘
       │
       │ 5. Intercambia código por token
       ▼
┌──────────────────────┐
│ Servidor de          │
│ Autorización (OAuth) │
└──────┬───────────────┘
       │
       │ 6. Retorna access token
       ▼
┌─────────────┐
│  Aplicación │
│   Cliente   │
└──────┬──────┘
       │
       │ 7. Usa token para acceder a FHIR API
       ▼
┌──────────────────────┐
│ Servidor FHIR        │
│ (con validación)     │
└──────────────────────┘
```

### Configuración SMART

El servidor FHIR expone su configuración SMART en:

```
GET /.well-known/smart-configuration
```

**Respuesta:**
```json
{
  "authorization_endpoint": "https://auth.example.com/oauth/authorize",
  "token_endpoint": "https://auth.example.com/oauth/token",
  "token_endpoint_auth_methods_supported": [
    "client_secret_basic",
    "client_secret_post"
  ],
  "scopes_supported": [
    "patient/*.read",
    "patient/*.write",
    "user/*.read",
    "user/*.write",
    "system/*.read",
    "system/*.write"
  ],
  "response_types_supported": ["code", "id_token"],
  "capabilities": [
    "launch-ehr",
    "launch-standalone",
    "client-public",
    "client-confidential-symmetric",
    "sso-openid-connect",
    "context-passthrough-banner",
    "context-banner",
    "context-style",
    "context-ehr-patient",
    "context-ehr-encounter"
  ]
}
```

---

## 🔑 OAuth 2.0 para FHIR

### Flujo de Código de Autorización

#### 1. Solicitar Autorización

```bash
GET https://auth.example.com/oauth/authorize?
  client_id=my-app-id&
  redirect_uri=https://myapp.example.com/callback&
  response_type=code&
  scope=patient/Patient.read+patient/Observation.read&
  state=random-state-value
```

#### 2. Usuario Autoriza

El usuario inicia sesión y autoriza el acceso.

#### 3. Servidor Redirige con Código

```
https://myapp.example.com/callback?
  code=authorization-code&
  state=random-state-value
```

#### 4. Intercambiar Código por Token

```bash
POST https://auth.example.com/oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&
code=authorization-code&
client_id=my-app-id&
client_secret=my-app-secret&
redirect_uri=https://myapp.example.com/callback
```

**Respuesta:**
```json
{
  "access_token": "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "scope": "patient/Patient.read patient/Observation.read",
  "patient": "patient-001"
}
```

#### 5. Usar Token para Acceder a FHIR

```bash
GET https://fhir.example.com/Patient/patient-001
Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Scopes SMART

| Scope | Significado |
|-------|-----------|
| `patient/*.read` | Leer todos los recursos del paciente |
| `patient/*.write` | Escribir todos los recursos del paciente |
| `patient/Patient.read` | Leer recurso Patient |
| `patient/Observation.read` | Leer recurso Observation |
| `user/*.read` | Leer todos los recursos del usuario |
| `user/*.write` | Escribir todos los recursos del usuario |
| `system/*.read` | Leer todos los recursos (acceso de sistema) |
| `system/*.write` | Escribir todos los recursos (acceso de sistema) |

---

## 🐍 OAuth 2.0 en Python

### Instalación

```bash
pip install requests-oauthlib
```

### Implementación Básica

```python
from requests_oauthlib import OAuth2Session
import json

# Configuración
client_id = "my-app-id"
client_secret = "my-app-secret"
authorization_base_url = "https://auth.example.com/oauth/authorize"
token_url = "https://auth.example.com/oauth/token"
redirect_uri = "https://myapp.example.com/callback"
fhir_api_url = "https://fhir.example.com"

# Paso 1: Crear sesión OAuth
oauth = OAuth2Session(
    client_id=client_id,
    redirect_uri=redirect_uri,
    scope=[
        "patient/Patient.read",
        "patient/Observation.read"
    ]
)

# Paso 2: Obtener URL de autorización
authorization_url, state = oauth.authorization_url(authorization_base_url)
print(f"Ir a: {authorization_url}")

# Paso 3: Usuario autoriza y obtiene código
# (En una aplicación web, esto sería manejado por el servidor)
authorization_response = "https://myapp.example.com/callback?code=..."

# Paso 4: Intercambiar código por token
token = oauth.fetch_token(
    token_url,
    client_secret=client_secret,
    authorization_response=authorization_response
)

print(f"Access Token: {token['access_token']}")
print(f"Expires in: {token['expires_in']} seconds")

# Paso 5: Usar token para acceder a FHIR
headers = {
    "Authorization": f"Bearer {token['access_token']}"
}

response = oauth.get(f"{fhir_api_url}/Patient")
patients = response.json()

print(f"Pacientes: {patients['total']}")
```

### Flujo Confidencial (Servidor a Servidor)

```python
import requests
from requests.auth import HTTPBasicAuth

# Configuración
client_id = "my-app-id"
client_secret = "my-app-secret"
token_url = "https://auth.example.com/oauth/token"
fhir_api_url = "https://fhir.example.com"

# Obtener token (sin intervención del usuario)
response = requests.post(
    token_url,
    data={
        "grant_type": "client_credentials",
        "scope": "system/*.read system/*.write"
    },
    auth=HTTPBasicAuth(client_id, client_secret)
)

token = response.json()
access_token = token['access_token']

# Usar token para acceder a FHIR
headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/fhir+json"
}

# Crear paciente
patient_data = {
    "resourceType": "Patient",
    "name": [
        {
            "family": "García",
            "given": ["Juan"]
        }
    ]
}

response = requests.post(
    f"{fhir_api_url}/Patient",
    json=patient_data,
    headers=headers
)

print(f"Status: {response.status_code}")
print(f"Created ID: {response.json()['id']}")
```

---

## ☁️ Google Cloud Healthcare API

### Autenticación con GCP

#### 1. Crear Credenciales de Servicio

```bash
# Crear cuenta de servicio
gcloud iam service-accounts create fhir-app \
  --display-name="FHIR Application"

# Crear clave JSON
gcloud iam service-accounts keys create key.json \
  --iam-account=fhir-app@PROJECT_ID.iam.gserviceaccount.com

# Otorgar permisos
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=serviceAccount:fhir-app@PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/healthcare.fhirResourceEditor
```

#### 2. Autenticar en Python

```python
from google.auth import default
from google.auth.transport.requests import Request
import requests

# Obtener credenciales
credentials, project = default()

# Refrescar token si es necesario
if credentials.expired:
    credentials.refresh(Request())

# Usar token para acceder a FHIR
headers = {
    "Authorization": f"Bearer {credentials.token}",
    "Content-Type": "application/fhir+json"
}

fhir_api_url = "https://healthcare.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/datasets/DATASET/fhirStores/FHIR_STORE/fhir"

# Crear paciente
patient_data = {
    "resourceType": "Patient",
    "name": [
        {
            "family": "García",
            "given": ["Juan"]
        }
    ]
}

response = requests.post(
    f"{fhir_api_url}/Patient",
    json=patient_data,
    headers=headers
)

print(f"Status: {response.status_code}")
print(f"Created: {response.json()['id']}")
```

#### 3. Usar Cliente de Google Cloud

```python
from google.cloud import healthcare_v1
from google.api_core.gapic_v1 import client_info as grpc_client_info

# Crear cliente
client = healthcare_v1.FhirStoreServiceClient()

# Construir nombre del recurso
parent = client.fhir_store_path(
    project="PROJECT_ID",
    location="LOCATION",
    dataset="DATASET",
    fhir_store="FHIR_STORE"
)

# Crear paciente
patient = {
    "resourceType": "Patient",
    "name": [
        {
            "family": "García",
            "given": ["Juan"]
        }
    ]
}

request = healthcare_v1.CreateFhirResourceRequest(
    parent=parent,
    type_="Patient",
    body=patient
)

response = client.create_fhir_resource(request=request)
print(f"Created: {response.name}")
```

---

## 📋 AuditEvent

Registra acciones en el sistema para auditoría:

```json
{
  "resourceType": "AuditEvent",
  "id": "audit-001",
  "type": {
    "system": "http://terminology.hl7.org/CodeSystem/audit-event-type",
    "code": "rest",
    "display": "RESTful Operation"
  },
  "subtype": [
    {
      "system": "http://hl7.org/fhir/restful-interaction",
      "code": "create",
      "display": "create"
    }
  ],
  "action": "C",
  "recorded": "2024-01-31T10:00:00Z",
  "outcome": "0",
  "outcomeDesc": "Success",
  "agent": [
    {
      "type": {
        "coding": [
          {
            "system": "http://terminology.hl7.org/CodeSystem/audit-event-agent-type",
            "code": "human",
            "display": "human user"
          }
        ]
      },
      "who": {
        "reference": "Practitioner/doc-001"
      },
      "name": "Dr. López",
      "requestor": true
    }
  ],
  "source": {
    "site": "Hospital Central",
    "observer": {
      "reference": "Device/fhir-server-001"
    },
    "type": [
      {
        "system": "http://terminology.hl7.org/CodeSystem/security-source-type",
        "code": "4",
        "display": "Application Server"
      }
    ]
  },
  "entity": [
    {
      "what": {
        "reference": "Patient/patient-001"
      },
      "type": {
        "system": "http://terminology.hl7.org/CodeSystem/audit-entity-type",
        "code": "2",
        "display": "System Object"
      },
      "role": {
        "system": "http://terminology.hl7.org/CodeSystem/object-role",
        "code": "1",
        "display": "Patient"
      },
      "lifecycle": {
        "system": "http://terminology.hl7.org/CodeSystem/audit-event-outcome",
        "code": "1",
        "display": "Creation"
      }
    }
  ]
}
```

### Crear AuditEvent en Python

```python
from fhir.resources.auditevent import AuditEvent, AuditEventAgent, AuditEventEntity, AuditEventSource
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.reference import Reference
import json
from datetime import datetime

# Crear AuditEvent
audit_event = AuditEvent(
    type=CodeableConcept(
        coding=[
            Coding(
                system="http://terminology.hl7.org/CodeSystem/audit-event-type",
                code="rest",
                display="RESTful Operation"
            )
        ]
    ),
    subtype=[
        CodeableConcept(
            coding=[
                Coding(
                    system="http://hl7.org/fhir/restful-interaction",
                    code="create"
                )
            ]
        )
    ],
    action="C",
    recorded=datetime.now().isoformat() + "Z",
    outcome="0",
    outcomeDesc="Success",
    agent=[
        AuditEventAgent(
            type=CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/audit-event-agent-type",
                        code="human"
                    )
                ]
            ),
            who=Reference(reference="Practitioner/doc-001"),
            name="Dr. López",
            requestor=True
        )
    ],
    source=AuditEventSource(
        site="Hospital Central",
        observer=Reference(reference="Device/fhir-server-001")
    ),
    entity=[
        AuditEventEntity(
            what=Reference(reference="Patient/patient-001"),
            type=CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/audit-entity-type",
                        code="2"
                    )
                ]
            )
        )
    ]
)

# Convertir a JSON
audit_json = audit_event.dict(by_alias=True, exclude_none=True)
print(json.dumps(audit_json, indent=2))
```

---

## 🛡️ Mejores Prácticas de Seguridad

### 1. Usar HTTPS Siempre

```python
# ❌ Incorrecto
url = "http://fhir-server.example.com/fhir/Patient"

# ✅ Correcto
url = "https://fhir-server.example.com/fhir/Patient"
```

### 2. Validar Certificados SSL

```python
import requests

# ❌ Incorrecto (inseguro)
response = requests.get(url, verify=False)

# ✅ Correcto
response = requests.get(url, verify=True)
```

### 3. Usar Tokens con Expiración

```python
import time

# Verificar expiración
if token['expires_in'] < 300:  # Menos de 5 minutos
    # Refrescar token
    token = refresh_token(refresh_token_value)
```

### 4. Implementar Rate Limiting

```python
import time
from functools import wraps

def rate_limit(calls_per_second=10):
    min_interval = 1.0 / calls_per_second
    last_called = [0.0]
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            elapsed = time.time() - last_called[0]
            wait_time = min_interval - elapsed
            if wait_time > 0:
                time.sleep(wait_time)
            result = func(*args, **kwargs)
            last_called[0] = time.time()
            return result
        return wrapper
    return decorator

@rate_limit(calls_per_second=10)
def get_patient(patient_id):
    return requests.get(f"{fhir_api_url}/Patient/{patient_id}")
```

### 5. Encriptar Datos Sensibles

```python
from cryptography.fernet import Fernet

# Generar clave
key = Fernet.generate_key()
cipher = Fernet(key)

# Encriptar
sensitive_data = "SSN: 123-45-6789"
encrypted = cipher.encrypt(sensitive_data.encode())

# Desencriptar
decrypted = cipher.decrypt(encrypted).decode()
```

### 6. Usar Variables de Entorno

```python
import os
from dotenv import load_dotenv

load_dotenv()

client_id = os.getenv("OAUTH_CLIENT_ID")
client_secret = os.getenv("OAUTH_CLIENT_SECRET")
fhir_api_url = os.getenv("FHIR_API_URL")

# Nunca hardcodear credenciales
```

### 7. Implementar Logging de Auditoría

```python
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(
    filename='fhir_audit.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Registrar acciones
def create_patient(patient_data, user_id):
    logger.info(f"User {user_id} creating patient")
    response = requests.post(f"{fhir_api_url}/Patient", json=patient_data)
    logger.info(f"Patient created: {response.json()['id']}")
    return response
```

---

## 📋 Cumplimiento Normativo

### HIPAA (Health Insurance Portability and Accountability Act)

**Requisitos:**
- ✅ Autenticación de usuarios
- ✅ Autorización basada en roles
- ✅ Auditoría de acceso
- ✅ Encriptación de datos en tránsito y en reposo
- ✅ Integridad de datos
- ✅ Disponibilidad de datos

**Implementación:**
```python
# Autenticación
def authenticate_user(username, password):
    # Verificar credenciales
    pass

# Autorización
def authorize_access(user_id, resource_type, action):
    # Verificar permisos
    pass

# Auditoría
def log_access(user_id, resource_id, action):
    # Registrar acceso
    pass

# Encriptación
def encrypt_data(data):
    # Encriptar datos
    pass
```

### GDPR (General Data Protection Regulation)

**Requisitos:**
- ✅ Consentimiento explícito
- ✅ Derecho al olvido
- ✅ Portabilidad de datos
- ✅ Notificación de brechas
- ✅ Evaluación de impacto

**Implementación:**
```python
# Consentimiento
def get_consent(patient_id):
    # Obtener consentimiento del paciente
    pass

# Derecho al olvido
def delete_patient_data(patient_id):
    # Eliminar todos los datos del paciente
    pass

# Portabilidad
def export_patient_data(patient_id):
    # Exportar datos en formato estándar
    pass

# Notificación de brechas
def notify_breach(patient_ids, breach_date):
    # Notificar a pacientes afectados
    pass
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Hardcodear credenciales

**Incorrecto:**
```python
client_id = "my-app-id"
client_secret = "my-app-secret"  # ❌ Nunca hardcodear
```

**Correcto:**
```python
import os
from dotenv import load_dotenv

load_dotenv()
client_id = os.getenv("OAUTH_CLIENT_ID")
client_secret = os.getenv("OAUTH_CLIENT_SECRET")
```

### ❌ Error 2: No validar certificados SSL

**Incorrecto:**
```python
response = requests.get(url, verify=False)  # ❌ Inseguro
```

**Correcto:**
```python
response = requests.get(url, verify=True)  # ✅ Seguro
```

### ❌ Error 3: No registrar acciones

**Incorrecto:**
```python
response = requests.post(f"{fhir_api_url}/Patient", json=data)
# Sin auditoría
```

**Correcto:**
```python
logger.info(f"User {user_id} creating patient")
response = requests.post(f"{fhir_api_url}/Patient", json=data)
logger.info(f"Patient created: {response.json()['id']}")
```

---

## 🧠 Verifica tu Comprensión

Prueba tu conocimiento sobre los conceptos clave de seguridad y autenticación en FHIR:

<details>
<summary><strong>Pregunta 1: Flujo de OAuth 2.0</strong></summary>

**¿Cuál es la diferencia principal entre el flujo de código de autorización (Authorization Code) y el flujo de credenciales de cliente (Client Credentials)?**

**Respuesta:**
- **Authorization Code**: Se utiliza cuando hay un usuario final involucrado. El usuario inicia sesión y autoriza el acceso. Es ideal para aplicaciones web y móviles que necesitan acceder a datos en nombre del usuario.
- **Client Credentials**: Se utiliza para comunicación servidor a servidor sin intervención del usuario. La aplicación se autentica directamente con sus propias credenciales. Es ideal para procesos automatizados y acceso de sistema.

**Ejemplo:**
- Authorization Code: Una aplicación de salud que accede a datos del paciente en su nombre
- Client Credentials: Un servicio de respaldo que sincroniza datos entre sistemas

</details>

<details>
<summary><strong>Pregunta 2: SMART Scopes</strong></summary>

**¿Qué significa el scope `patient/Observation.read` y cómo se diferencia de `system/Observation.read`?**

**Respuesta:**
- **`patient/Observation.read`**: Permite leer observaciones del paciente específico autenticado. El acceso está limitado a los datos del paciente actual.
- **`system/Observation.read`**: Permite leer todas las observaciones en el sistema sin restricción de paciente. Requiere permisos de nivel de sistema.

**Implicaciones de seguridad:**
- `patient/*` es más restrictivo y seguro (acceso limitado)
- `system/*` es más permisivo y requiere mayor confianza en la aplicación

</details>

<details>
<summary><strong>Pregunta 3: Configuración SMART</strong></summary>

**¿Por qué es importante que un servidor FHIR exponga su configuración SMART en `/.well-known/smart-configuration`?**

**Respuesta:**
Este endpoint permite que las aplicaciones cliente descubran dinámicamente:
- Los endpoints de autorización y token del servidor
- Los scopes soportados
- Los métodos de autenticación disponibles
- Las capacidades del servidor (launch-ehr, launch-standalone, etc.)

**Ventajas:**
- Las aplicaciones no necesitan hardcodear URLs de autorización
- Facilita la integración con múltiples servidores FHIR
- Permite que los servidores cambien su configuración sin romper las aplicaciones

</details>

<details>
<summary><strong>Pregunta 4: AuditEvent y Cumplimiento</strong></summary>

**¿Cuál es el propósito de crear registros AuditEvent y cómo contribuye al cumplimiento de HIPAA?**

**Respuesta:**
Los AuditEvents registran:
- **Quién** accedió a los datos (agente/usuario)
- **Qué** datos fueron accedidos (entidad)
- **Cuándo** se accedió (timestamp)
- **Por qué** se accedió (acción)
- **Resultado** de la acción (éxito/fallo)

**Cumplimiento HIPAA:**
- Proporciona trazabilidad completa de acceso a datos de salud
- Permite detectar accesos no autorizados
- Facilita investigaciones de brechas de seguridad
- Demuestra cumplimiento de requisitos de auditoría

</details>

<details>
<summary><strong>Pregunta 5: Mejores Prácticas de Seguridad</strong></summary>

**¿Por qué es crítico usar variables de entorno para credenciales en lugar de hardcodearlas en el código?**

**Respuesta:**
**Riesgos de hardcodear credenciales:**
- Las credenciales quedan expuestas en el repositorio de código
- Cualquiera con acceso al código puede obtener las credenciales
- Es imposible cambiar credenciales sin modificar el código
- Las credenciales se incluyen en backups y logs

**Ventajas de variables de entorno:**
- Las credenciales se mantienen fuera del código fuente
- Se pueden cambiar sin recompilar la aplicación
- Diferentes entornos (desarrollo, prueba, producción) pueden tener credenciales diferentes
- Facilita el cumplimiento de políticas de seguridad

**Ejemplo seguro:**
```python
import os
from dotenv import load_dotenv

load_dotenv()
client_id = os.getenv("OAUTH_CLIENT_ID")
client_secret = os.getenv("OAUTH_CLIENT_SECRET")
```

</details>

---

## ✅ Lista de Verificación de Finalización

Antes de completar el curso, asegúrate de que puedas:

- [ ] Explicar SMART on FHIR
- [ ] Implementar OAuth 2.0
- [ ] Autenticar con Google Cloud Healthcare API
- [ ] Crear AuditEvents
- [ ] Implementar control de acceso basado en roles
- [ ] Encriptar datos sensibles
- [ ] Usar variables de entorno
- [ ] Implementar logging de auditoría
- [ ] Cumplir con HIPAA
- [ ] Cumplir con GDPR

---

## 📝 Resumen de Conocimientos

### Conceptos Clave

| Concepto | Definición |
|----------|-----------|
| **SMART on FHIR** | Estándar para acceso seguro a FHIR |
| **OAuth 2.0** | Protocolo de autorización |
| **Access Token** | Credencial para acceder a recursos |
| **Scope** | Permisos solicitados |
| **AuditEvent** | Registro de acciones |
| **HIPAA** | Regulación de privacidad en salud |
| **GDPR** | Regulación de privacidad en datos |

### Flujos de Autenticación

| Flujo | Uso |
|------|-----|
| Authorization Code | Aplicaciones web |
| Client Credentials | Servidor a servidor |
| Implicit | Aplicaciones de una sola página |
| Resource Owner Password | Aplicaciones de confianza |

---

## 🔗 Recursos Adicionales

- [SMART on FHIR Specification](http://www.smartonhfir.org/)
- [OAuth 2.0 Authorization Framework](https://tools.ietf.org/html/rfc6749)
- [FHIR AuditEvent Resource](https://www.hl7.org/fhir/auditevent.html)
- [HIPAA Compliance Guide](https://www.hhs.gov/hipaa/)
- [GDPR Compliance Guide](https://gdpr-info.eu/)

---

## 🎓 Conclusión del Curso

**¡Felicidades! Has completado el Módulo 7 de Seguridad y Autenticación.** 🎉

### Resumen del Curso

Has aprendido:

1. **Módulo 1**: Interoperabilidad en Salud
   - Problemas de sistemas fragmentados
   - Niveles de interoperabilidad
   - Actores del ecosistema
   - Estándares (HL7 v2, FHIR, DICOM, IHE)

2. **Módulo 2**: Fundamentos de FHIR
   - Arquitectura de FHIR
   - Estructura de recursos
   - Recursos básicos (Patient, Practitioner, Organization)
   - Trabajar con Python

3. **Módulo 3**: Recursos y Modelado de Datos
   - Cardinality y Must Support
   - Extensiones
   - Terminologías (LOINC, SNOMED, UCUM)
   - Modelar datos clínicos

4. **Módulo 4**: REST API y Búsquedas
   - Operaciones CRUD
   - Búsquedas avanzadas
   - _include y _revinclude
   - Paginación y ordenamiento

5. **Módulo 5**: Bundles, Transacciones y Operaciones
   - Tipos de Bundle
   - Transacciones vs lotes
   - Referencias temporales
   - Operaciones especiales

6. **Módulo 6**: Terminología y Validación
   - CodeSystems y ValueSets
   - Binding strength
   - Validación de recursos
   - OperationOutcome

7. **Módulo 7**: Seguridad y Autenticación
   - SMART on FHIR
   - OAuth 2.0
   - Google Cloud Healthcare API
   - Auditoría y cumplimiento normativo

### Próximos Pasos

- 🔨 Implementa un proyecto FHIR completo
- 📚 Estudia perfiles específicos (US Core, IPS, etc.)
- 🌍 Participa en comunidades FHIR
- 📖 Lee la especificación completa de FHIR
- 🏥 Colabora con profesionales de salud

### Recursos Recomendados

- [FHIR Official Website](https://www.hl7.org/fhir/)
- [FHIR Community](https://chat.fhir.org/)
- [FHIR Zulip Chat](https://fhir.zulipchat.com/)
- [HL7 International](https://www.hl7.org/)

---

**¡Gracias por completar el FHIR Mastery Workshop!** 🚀

Ahora tienes las habilidades para implementar soluciones FHIR profesionales y seguras.
