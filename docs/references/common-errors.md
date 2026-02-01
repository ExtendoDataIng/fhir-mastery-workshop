# ⚠️ Guía de Errores Comunes FHIR

**Diagnóstico y solución de errores en FHIR**

---

## 🔴 Errores HTTP

### 400 Bad Request

**Síntoma:** La solicitud es inválida

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {
        "text": "Invalid search parameter: 'invalid-param'"
      }
    }
  ]
}
```

**Causas Comunes:**
- Parámetro de búsqueda incorrecto
- Formato JSON inválido
- Parámetro mal codificado

**Soluciones:**
```bash
# ❌ Incorrecto
GET /Patient?invalid-param=value

# ✅ Correcto
GET /Patient?name=García

# ❌ Incorrecto (JSON mal formado)
POST /Patient
{"name": "Juan" "gender": "male"}

# ✅ Correcto
POST /Patient
{"name": "Juan", "gender": "male"}
```

---

### 401 Unauthorized

**Síntoma:** Falta autenticación

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "security",
      "details": {
        "text": "Authentication required"
      }
    }
  ]
}
```

**Causas Comunes:**
- Token expirado
- Token inválido
- Falta header Authorization

**Soluciones:**
```bash
# ❌ Incorrecto (sin token)
GET /Patient

# ✅ Correcto (con token)
GET /Patient
Authorization: Bearer eyJhbGciOiJSUzI1NiIs...

# ❌ Incorrecto (token expirado)
Authorization: Bearer old-expired-token

# ✅ Correcto (token válido)
Authorization: Bearer new-valid-token
```

---

### 403 Forbidden

**Síntoma:** Acceso denegado

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "security",
      "details": {
        "text": "Access denied"
      }
    }
  ]
}
```

**Causas Comunes:**
- Permisos insuficientes
- Recurso restringido
- Rol de usuario incorrecto

**Soluciones:**
- Verificar permisos del usuario
- Solicitar acceso al administrador
- Usar cuenta con permisos suficientes

---

### 404 Not Found

**Síntoma:** Recurso no existe

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "not-found",
      "details": {
        "text": "Resource not found"
      }
    }
  ]
}
```

**Causas Comunes:**
- ID de recurso incorrecto
- Recurso eliminado
- Ruta incorrecta

**Soluciones:**
```bash
# ❌ Incorrecto (ID no existe)
GET /Patient/invalid-id

# ✅ Correcto (ID válido)
GET /Patient/patient-001

# ❌ Incorrecto (ruta incorrecta)
GET /Patients/patient-001

# ✅ Correcto
GET /Patient/patient-001
```

---

### 409 Conflict

**Síntoma:** Conflicto de versión

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "conflict",
      "details": {
        "text": "Resource version mismatch"
      }
    }
  ]
}
```

**Causas Comunes:**
- Versión desactualizada
- Actualización concurrente
- Recurso modificado por otro usuario

**Soluciones:**
```bash
# ❌ Incorrecto (versión antigua)
PUT /Patient/patient-001
{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {"versionId": "1"},
  ...
}

# ✅ Correcto (versión actual)
PUT /Patient/patient-001
{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {"versionId": "2"},
  ...
}
```

---

### 422 Unprocessable Entity

**Síntoma:** Validación fallida

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "required",
      "details": {
        "text": "name is required"
      },
      "expression": ["Patient.name"]
    }
  ]
}
```

**Causas Comunes:**
- Campo requerido falta
- Tipo de dato incorrecto
- Valor fuera de rango

**Soluciones:**
```bash
# ❌ Incorrecto (falta nombre)
POST /Patient
{
  "resourceType": "Patient",
  "gender": "male"
}

# ✅ Correcto (con nombre)
POST /Patient
{
  "resourceType": "Patient",
  "name": [{"family": "García", "given": ["Juan"]}],
  "gender": "male"
}

# ❌ Incorrecto (tipo incorrecto)
POST /Patient
{
  "resourceType": "Patient",
  "birthDate": 1980  // Debe ser string

# ✅ Correcto
POST /Patient
{
  "resourceType": "Patient",
  "birthDate": "1980-05-15"
}
```

---

### 500 Internal Server Error

**Síntoma:** Error del servidor

```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "exception",
      "details": {
        "text": "Internal server error"
      }
    }
  ]
}
```

**Causas Comunes:**
- Error en el servidor FHIR
- Base de datos no disponible
- Recurso corrupto

**Soluciones:**
- Verificar estado del servidor
- Revisar logs del servidor
- Reiniciar servidor si es necesario
- Contactar administrador

---

## 🔍 Interpretación de OperationOutcome

### Estructura Completa

```json
{
  "resourceType": "OperationOutcome",
  "id": "outcome-001",
  "issue": [
    {
      "severity": "error",           // fatal, error, warning, information
      "code": "required",            // Tipo de problema
      "details": {
        "coding": [
          {
            "system": "http://hl7.org/fhir/issue-type",
            "code": "required"
          }
        ],
        "text": "name is required"
      },
      "expression": ["Patient.name"], // Dónde está el problema
      "location": ["Patient.name"]    // Ubicación en JSON
    }
  ]
}
```

### Códigos de Problema

| Código | Significado | Ejemplo |
|--------|-----------|---------|
| `required` | Campo obligatorio falta | `name` es requerido |
| `invalid` | Valor inválido | Formato de email incorrecto |
| `structure` | Estructura incorrecta | JSON mal formado |
| `not-found` | Recurso no existe | ID no encontrado |
| `conflict` | Conflicto de datos | Versión desactualizada |
| `processing` | Error de procesamiento | Error interno |
| `not-supported` | No soportado | Operación no permitida |
| `security` | Error de seguridad | Autenticación fallida |

---

## 🔐 Errores de Autenticación

### Token Expirado

**Síntoma:**
```
401 Unauthorized
"Token expired"
```

**Solución:**
```python
from google.auth.transport.requests import Request

# Refrescar token
if credentials.expired:
    credentials.refresh(Request())
```

### Token Inválido

**Síntoma:**
```
401 Unauthorized
"Invalid token"
```

**Solución:**
```python
# Obtener nuevo token
credentials, project = default()
token = credentials.token
```

### Falta Header Authorization

**Síntoma:**
```
401 Unauthorized
"Authorization header missing"
```

**Solución:**
```python
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/fhir+json"
}
```

---

## ✅ Errores de Validación

### Campo Requerido Falta

```json
{
  "issue": [
    {
      "severity": "error",
      "code": "required",
      "details": {"text": "name is required"},
      "expression": ["Patient.name"]
    }
  ]
}
```

**Solución:** Agregar el campo requerido

```json
{
  "resourceType": "Patient",
  "name": [{"family": "García", "given": ["Juan"]}]
}
```

### Tipo de Dato Incorrecto

```json
{
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {"text": "birthDate must be a date"},
      "expression": ["Patient.birthDate"]
    }
  ]
}
```

**Solución:** Usar tipo correcto

```json
{
  "birthDate": "1980-05-15"  // String, no número
}
```

### Valor Fuera de Rango

```json
{
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {"text": "gender must be one of: male, female, other, unknown"},
      "expression": ["Patient.gender"]
    }
  ]
}
```

**Solución:** Usar valor válido

```json
{
  "gender": "male"  // Uno de los valores permitidos
}
```

---

## 🐍 Errores Comunes en Python

### ImportError

```python
# ❌ Incorrecto
from fhir.resources import Patient

# ✅ Correcto
from fhir.resources.patient import Patient
```

### AttributeError

```python
# ❌ Incorrecto
patient.name = "Juan García"

# ✅ Correcto
from fhir.resources.humanname import HumanName
patient.name = [HumanName(family="García", given=["Juan"])]
```

### ConnectionError

```python
# ❌ Incorrecto (servidor no disponible)
response = requests.get("http://localhost:8080/fhir/Patient")

# ✅ Correcto (con manejo de errores)
try:
    response = requests.get("http://localhost:8080/fhir/Patient", timeout=10)
except requests.exceptions.ConnectionError:
    print("Error: No se puede conectar al servidor")
```

### JSONDecodeError

```python
# ❌ Incorrecto (respuesta no es JSON)
data = response.json()

# ✅ Correcto (con validación)
try:
    data = response.json()
except requests.exceptions.JSONDecodeError:
    print("Error: Respuesta no es JSON válido")
```

---

## 🔧 Técnicas de Debugging

### 1. Verificar Respuesta Completa

```python
response = requests.get(url)
print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
print(f"Body: {response.text}")
```

### 2. Usar Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Request: {url}")
logger.debug(f"Response: {response.json()}")
```

### 3. Validar JSON

```python
import json

try:
    data = json.loads(response.text)
    print("JSON válido")
except json.JSONDecodeError as e:
    print(f"JSON inválido: {e}")
```

### 4. Inspeccionar Recurso

```python
from fhir.resources.patient import Patient

patient = Patient(**response.json())
print(f"ID: {patient.id}")
print(f"Nombre: {patient.name}")
print(f"Género: {patient.gender}")
```

---

## 📋 Checklist de Debugging

- [ ] ¿Servidor FHIR está corriendo?
- [ ] ¿URL es correcta?
- [ ] ¿Parámetros de búsqueda son válidos?
- [ ] ¿Token de autenticación es válido?
- [ ] ¿Formato JSON es correcto?
- [ ] ¿Campos requeridos están presentes?
- [ ] ¿Tipos de datos son correctos?
- [ ] ¿Valores están dentro del rango permitido?
- [ ] ¿Permisos son suficientes?
- [ ] ¿Logs del servidor muestran errores?

---

**Última actualización:** 31 de enero de 2024
