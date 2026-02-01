# ⚡ Tarjeta de Referencia Rápida FHIR

## 🚀 Operaciones REST Básicas

```bash
# Crear recurso
POST /Patient
Content-Type: application/fhir+json
{ "resourceType": "Patient", ... }

# Leer recurso
GET /Patient/123

# Actualizar recurso
PUT /Patient/123
{ "resourceType": "Patient", "id": "123", ... }

# Actualizar parcial
PATCH /Patient/123
[{ "op": "replace", "path": "/name/0/given/0", "value": "John" }]

# Eliminar recurso
DELETE /Patient/123

# Buscar recursos
GET /Patient?name=John&birthdate=1980-01-01

# Operación personalizada
POST /Patient/$validate
{ "resource": { ... } }
```

---

## 🔍 Parámetros de Búsqueda Comunes

### Patient
```
?name=John                    # Búsqueda por nombre
?birthdate=1980-01-01         # Búsqueda por fecha de nacimiento
?gender=male                  # Búsqueda por género
?identifier=MRN|12345         # Búsqueda por identificador
?address-city=Madrid          # Búsqueda por ciudad
?telecom=555-1234             # Búsqueda por teléfono
?_count=10&_offset=0          # Paginación
?_sort=name                   # Ordenamiento
```

### Observation
```
?code=2345-7                  # Búsqueda por código LOINC
?subject=Patient/123          # Búsqueda por paciente
?date=2024-01-01              # Búsqueda por fecha
?value-quantity=gt100         # Búsqueda por valor
?status=final                 # Búsqueda por estado
```

### Encounter
```
?subject=Patient/123          # Búsqueda por paciente
?date=2024-01-01              # Búsqueda por fecha
?status=finished              # Búsqueda por estado
?type=AMB                     # Búsqueda por tipo
```

---

## 📝 Prefijos de Búsqueda

| Prefijo | Significado | Ejemplo |
|---------|-------------|---------|
| `eq` | Igual | `value=eq100` |
| `ne` | No igual | `value=ne100` |
| `lt` | Menor que | `date=lt2024-01-01` |
| `le` | Menor o igual | `date=le2024-01-01` |
| `gt` | Mayor que | `value=gt100` |
| `ge` | Mayor o igual | `value=ge100` |
| `sa` | Comienza con | `name=sa John` |
| `eb` | Termina con | `name=eb Smith` |
| `co` | Contiene | `name=co John` |
| `ex` | Existe | `name=ex true` |

---

## 🏷️ Modificadores de Búsqueda

```
?name:exact=John              # Búsqueda exacta
?name:contains=john           # Búsqueda parcial
?birthdate:missing=false      # Excluir valores faltantes
?subject:Patient=123          # Especificar tipo de recurso
?code:text=glucose            # Búsqueda por texto
?_include=Patient:general-practitioner  # Incluir referencias
?_revinclude=Observation:subject        # Incluir referencias inversas
```

---

## 🔗 Operaciones Comunes

```bash
# Validar recurso
POST /Patient/$validate
{ "resource": { ... } }

# Búsqueda de texto completo
GET /Patient?_text=diabetes

# Búsqueda con múltiples criterios
GET /Patient?name=John&birthdate=1980-01-01&gender=male

# Búsqueda con OR
GET /Patient?name=John,Jane

# Búsqueda con AND
GET /Patient?name=John&family=Smith

# Obtener capacidades del servidor
GET /metadata

# Operación de transacción
POST /
{ "resourceType": "Bundle", "type": "transaction", ... }
```

---

## 📦 Estructura de Recurso Básica

```json
{
  "resourceType": "Patient",
  "id": "123",
  "meta": {
    "versionId": "1",
    "lastUpdated": "2024-01-01T12:00:00Z",
    "profile": ["http://hl7.org/fhir/StructureDefinition/Patient"]
  },
  "text": {
    "status": "generated",
    "div": "<div>John Smith</div>"
  },
  "identifier": [
    {
      "use": "official",
      "system": "http://hospital.example.com/mrn",
      "value": "12345"
    }
  ],
  "active": true,
  "name": [
    {
      "use": "official",
      "family": "Smith",
      "given": ["John"]
    }
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "555-1234",
      "use": "mobile"
    }
  ],
  "gender": "male",
  "birthDate": "1980-01-01",
  "address": [
    {
      "use": "home",
      "line": ["123 Main St"],
      "city": "Madrid",
      "state": "Madrid",
      "postalCode": "28001",
      "country": "Spain"
    }
  ]
}
```

---

## 🎯 Tipos de Datos Comunes

| Tipo | Ejemplo | Descripción |
|------|---------|-------------|
| `string` | `"John"` | Texto |
| `integer` | `42` | Número entero |
| `decimal` | `98.6` | Número decimal |
| `boolean` | `true` | Verdadero/Falso |
| `date` | `"1980-01-01"` | Fecha (YYYY-MM-DD) |
| `dateTime` | `"2024-01-01T12:00:00Z"` | Fecha y hora |
| `time` | `"12:00:00"` | Hora |
| `instant` | `"2024-01-01T12:00:00.000Z"` | Timestamp |
| `code` | `"male"` | Código de vocabulario |
| `uri` | `"http://example.com"` | URI |
| `url` | `"https://example.com"` | URL |
| `canonical` | `"http://hl7.org/fhir/..."` | URL canónica |
| `uuid` | `"550e8400-e29b-41d4-a716-446655440000"` | UUID |
| `base64Binary` | `"SGVsbG8gV29ybGQ="` | Datos binarios codificados |

---

## 🔐 Códigos de Estado HTTP

| Código | Significado | Descripción |
|--------|-------------|-------------|
| `200` | OK | Operación exitosa |
| `201` | Created | Recurso creado |
| `204` | No Content | Operación exitosa sin contenido |
| `400` | Bad Request | Solicitud inválida |
| `401` | Unauthorized | Autenticación requerida |
| `403` | Forbidden | Acceso denegado |
| `404` | Not Found | Recurso no encontrado |
| `409` | Conflict | Conflicto (ej: versión) |
| `422` | Unprocessable Entity | Validación fallida |
| `500` | Internal Server Error | Error del servidor |

---

## 🛡️ Autenticación

### Basic Auth
```bash
curl -H "Authorization: Basic base64(username:password)" \
  https://fhir.example.com/Patient
```

### Bearer Token (OAuth2)
```bash
curl -H "Authorization: Bearer token123" \
  https://fhir.example.com/Patient
```

### API Key
```bash
curl -H "X-API-Key: key123" \
  https://fhir.example.com/Patient
```

---

## 📊 Códigos Comunes

### Género (Patient.gender)
- `male` - Masculino
- `female` - Femenino
- `other` - Otro
- `unknown` - Desconocido

### Estado de Observación (Observation.status)
- `registered` - Registrado
- `preliminary` - Preliminar
- `final` - Final
- `amended` - Enmendado
- `cancelled` - Cancelado
- `entered-in-error` - Entrada en error
- `unknown` - Desconocido

### Estado de Encuentro (Encounter.status)
- `planned` - Planificado
- `arrived` - Llegado
- `triaged` - Triado
- `in-progress` - En progreso
- `onleave` - De permiso
- `finished` - Finalizado
- `cancelled` - Cancelado

### Clase de Encuentro (Encounter.class)
- `AMB` - Ambulatorio
- `EMER` - Emergencia
- `IMP` - Internación
- `OBSENC` - Observación
- `PRENC` - Pre-admisión
- `SS` - Servicio de salud

---

## 🔗 Sistemas de Códigos Comunes

| Sistema | URL | Ejemplo |
|---------|-----|---------|
| **SNOMED CT** | `http://snomed.info/sct` | `73211009` |
| **LOINC** | `http://loinc.org` | `2345-7` |
| **ICD-10** | `http://hl7.org/fhir/sid/icd-10-cm` | `E11.9` |
| **RxNorm** | `http://www.nlm.nih.gov/research/umls/rxnorm` | `1049502` |
| **UCUM** | `http://unitsofmeasure.org` | `mg/dL` |
| **HL7 v2** | `http://terminology.hl7.org/CodeSystem/v2-...` | Varios |

---

## 🐍 Python - Ejemplo Rápido

```python
import requests
import json

# Configuración
BASE_URL = "http://localhost:8080/fhir"
HEADERS = {"Content-Type": "application/fhir+json"}

# Crear paciente
patient = {
    "resourceType": "Patient",
    "name": [{"given": ["John"], "family": "Smith"}],
    "gender": "male",
    "birthDate": "1980-01-01"
}

response = requests.post(f"{BASE_URL}/Patient", 
                        json=patient, 
                        headers=HEADERS)
patient_id = response.json()["id"]

# Leer paciente
response = requests.get(f"{BASE_URL}/Patient/{patient_id}")
print(json.dumps(response.json(), indent=2))

# Buscar pacientes
response = requests.get(f"{BASE_URL}/Patient?name=John")
print(f"Encontrados: {response.json()['total']} pacientes")

# Actualizar paciente
patient["id"] = patient_id
patient["name"][0]["given"] = ["Jonathan"]
response = requests.put(f"{BASE_URL}/Patient/{patient_id}", 
                       json=patient, 
                       headers=HEADERS)

# Eliminar paciente
response = requests.delete(f"{BASE_URL}/Patient/{patient_id}")
```

---

## 🌐 JavaScript/Node.js - Ejemplo Rápido

```javascript
const axios = require('axios');

const BASE_URL = 'http://localhost:8080/fhir';
const headers = { 'Content-Type': 'application/fhir+json' };

// Crear paciente
const patient = {
  resourceType: 'Patient',
  name: [{ given: ['John'], family: 'Smith' }],
  gender: 'male',
  birthDate: '1980-01-01'
};

axios.post(`${BASE_URL}/Patient`, patient, { headers })
  .then(res => {
    const patientId = res.data.id;
    console.log(`Paciente creado: ${patientId}`);
    
    // Leer paciente
    return axios.get(`${BASE_URL}/Patient/${patientId}`);
  })
  .then(res => console.log(JSON.stringify(res.data, null, 2)))
  .catch(err => console.error(err.response.data));
```

---

## 🔍 Validación Rápida

```bash
# Validar recurso JSON
curl -X POST http://localhost:8080/fhir/Patient/\$validate \
  -H "Content-Type: application/fhir+json" \
  -d @patient.json

# Respuesta exitosa
{
  "resourceType": "OperationOutcome",
  "issue": []
}

# Respuesta con errores
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {
        "text": "Element 'birthDate': Invalid date format"
      }
    }
  ]
}
```

---

## 📚 Recursos Rápidos

| Recurso | Descripción | Ejemplo |
|---------|-------------|---------|
| **Patient** | Paciente | Datos demográficos |
| **Practitioner** | Profesional | Médico, enfermero |
| **Organization** | Organización | Hospital, clínica |
| **Encounter** | Encuentro | Cita, consulta |
| **Observation** | Observación | Signos vitales, laboratorio |
| **Condition** | Condición | Diagnóstico |
| **MedicationRequest** | Prescripción | Medicamento |
| **DiagnosticReport** | Informe | Resultados |
| **Bundle** | Paquete | Múltiples recursos |

---

## ⚙️ Configuración Rápida - Docker

```bash
# Iniciar HAPI FHIR
docker run -d -p 8080:8080 \
  -e HAPI_FHIR_VERSION=R4 \
  hapiproject/hapi:latest

# Verificar
curl http://localhost:8080/fhir/metadata

# Detener
docker stop <container_id>
```

---

## 🎓 Checklist de Aprendizaje

- [ ] Entiendo la estructura básica de un recurso FHIR
- [ ] Puedo crear un recurso usando REST
- [ ] Puedo leer un recurso usando REST
- [ ] Puedo actualizar un recurso usando REST
- [ ] Puedo eliminar un recurso usando REST
- [ ] Puedo buscar recursos con parámetros
- [ ] Entiendo los códigos de estado HTTP
- [ ] Puedo validar un recurso
- [ ] Entiendo las referencias entre recursos
- [ ] Puedo usar Bundles para transacciones

---

**Última actualización**: 2024-01-31
**Versión FHIR**: R4 (4.0.1)

