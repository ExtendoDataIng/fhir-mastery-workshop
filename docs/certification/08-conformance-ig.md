# 📚 Módulo 8: Conformance e Implementation Guides

**⏱️ Duración:** 2 horas  
**📊 Nivel:** Intermedio-Avanzado  
**🎯 Enfoque:** Conformance resources, profiles, y implementation guides

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender CapabilityStatement y sus componentes
- ✅ Leer y interpretar StructureDefinitions
- ✅ Comprender Implementation Guides (IGs)
- ✅ Trabajar con US Core Implementation Guide
- ✅ Validar recursos contra profiles
- ✅ Usar cardinality y constraints
- ✅ Implementar validación en Python
- ✅ Navegar la especificación FHIR

---

## 📋 CapabilityStatement: Qué Puede Hacer un Servidor

### ¿Qué es CapabilityStatement?

Un **CapabilityStatement** describe las capacidades de un servidor FHIR: qué recursos soporta, qué operaciones puede realizar, y cómo interactuar con él.

Es como un "menú" del servidor FHIR.

### Estructura Básica

```json
{
  "resourceType": "CapabilityStatement",
  "url": "http://example.com/fhir/CapabilityStatement/server",
  "version": "1.0.0",
  "name": "ExampleServerCapabilities",
  "title": "Example FHIR Server Capabilities",
  "status": "active",
  "date": "2024-02-01",
  "publisher": "Example Organization",
  "kind": "instance",
  "software": {
    "name": "Example FHIR Server",
    "version": "1.0.0"
  },
  "implementation": {
    "description": "Example FHIR Server Implementation",
    "url": "http://example.com/fhir"
  },
  "fhirVersion": "4.0.1",
  "format": ["application/fhir+json", "application/fhir+xml"],
  "rest": [
    {
      "mode": "server",
      "documentation": "Main FHIR API",
      "security": {
        "cors": true,
        "service": [
          {
            "coding": [
              {
                "system": "http://terminology.hl7.org/CodeSystem/restful-security-service",
                "code": "OAuth"
              }
            ]
          }
        ]
      },
      "resource": [
        {
          "type": "Patient",
          "profile": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
          "documentation": "Patient resource with US Core profile",
          "interaction": [
            {
              "code": "read",
              "documentation": "Read a Patient by ID"
            },
            {
              "code": "search-type",
              "documentation": "Search for Patients"
            },
            {
              "code": "create",
              "documentation": "Create a new Patient"
            },
            {
              "code": "update",
              "documentation": "Update an existing Patient"
            }
          ],
          "searchParam": [
            {
              "name": "family",
              "type": "string",
              "documentation": "Search by family name"
            },
            {
              "name": "given",
              "type": "string",
              "documentation": "Search by given name"
            },
            {
              "name": "birthdate",
              "type": "date",
              "documentation": "Search by birth date"
            },
            {
              "name": "gender",
              "type": "token",
              "documentation": "Search by gender"
            }
          ]
        },
        {
          "type": "Observation",
          "profile": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-observation-lab",
          "documentation": "Observation resource with US Core Lab profile",
          "interaction": [
            {
              "code": "read"
            },
            {
              "code": "search-type"
            }
          ]
        }
      ],
      "operation": [
        {
          "name": "validate",
          "definition": "http://hl7.org/fhir/OperationDefinition/Resource-validate"
        },
        {
          "name": "search",
          "definition": "http://hl7.org/fhir/OperationDefinition/Resource-search"
        }
      ]
    }
  ]
}
```

### Componentes Principales

#### 1. **Metadata (Información del Servidor)**

```json
{
  "name": "ExampleServerCapabilities",
  "title": "Example FHIR Server Capabilities",
  "status": "active",
  "date": "2024-02-01",
  "publisher": "Example Organization",
  "fhirVersion": "4.0.1"
}
```

| Campo | Significado |
|-------|------------|
| `name` | Identificador único del CapabilityStatement |
| `title` | Título legible |
| `status` | draft, active, retired, unknown |
| `fhirVersion` | Versión de FHIR soportada (4.0.1, 4.3.0, etc.) |
| `format` | Formatos soportados (JSON, XML) |

#### 2. **Software Information**

```json
{
  "software": {
    "name": "Example FHIR Server",
    "version": "1.0.0",
    "releaseDate": "2024-01-15"
  }
}
```

#### 3. **Implementation Details**

```json
{
  "implementation": {
    "description": "Example FHIR Server Implementation",
    "url": "http://example.com/fhir"
  }
}
```

#### 4. **REST Capabilities**

Define qué recursos y operaciones soporta el servidor:

```json
{
  "rest": [
    {
      "mode": "server",
      "documentation": "Main FHIR API",
      "resource": [
        {
          "type": "Patient",
          "profile": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
          "interaction": [
            {"code": "read"},
            {"code": "search-type"},
            {"code": "create"},
            {"code": "update"}
          ],
          "searchParam": [
            {"name": "family", "type": "string"},
            {"name": "given", "type": "string"}
          ]
        }
      ]
    }
  ]
}
```

### Interacciones Soportadas

| Interacción | Descripción | Método HTTP |
|------------|-------------|------------|
| `read` | Leer un recurso por ID | GET /Resource/{id} |
| `vread` | Leer una versión específica | GET /Resource/{id}/_history/{vid} |
| `update` | Actualizar un recurso | PUT /Resource/{id} |
| `patch` | Actualizar parcialmente | PATCH /Resource/{id} |
| `delete` | Eliminar un recurso | DELETE /Resource/{id} |
| `create` | Crear un nuevo recurso | POST /Resource |
| `search-type` | Buscar recursos | GET /Resource?param=value |
| `search-system` | Búsqueda global | GET /?param=value |
| `history-type` | Historial de cambios | GET /Resource/_history |
| `history-system` | Historial global | GET /_history |

### Parámetros de Búsqueda

```json
{
  "searchParam": [
    {
      "name": "family",
      "type": "string",
      "documentation": "Search by family name"
    },
    {
      "name": "birthdate",
      "type": "date",
      "documentation": "Search by birth date"
    },
    {
      "name": "gender",
      "type": "token",
      "documentation": "Search by gender"
    }
  ]
}
```

### Obtener CapabilityStatement de un Servidor

```bash
# Obtener el CapabilityStatement de un servidor
curl -X GET "http://fhir-server.example.com/fhir/metadata"

# Respuesta: CapabilityStatement completo
```

```python
import requests

# Obtener CapabilityStatement
url = "http://fhir-server.example.com/fhir/metadata"
response = requests.get(url)
capability_statement = response.json()

# Verificar qué recursos soporta
for resource in capability_statement['rest'][0]['resource']:
    print(f"Recurso: {resource['type']}")
    print(f"Profile: {resource.get('profile', 'N/A')}")
    print(f"Interacciones: {[i['code'] for i in resource['interaction']]}")
    print()
```

---

## 🏗️ StructureDefinition: Cómo Leer Profiles

### ¿Qué es StructureDefinition?

Un **StructureDefinition** define la estructura de un recurso o profile. Es como un "esquema" que especifica:
- Qué campos son obligatorios
- Qué campos son opcionales
- Qué valores son permitidos
- Qué restricciones aplican

### Estructura Básica

```json
{
  "resourceType": "StructureDefinition",
  "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
  "version": "3.1.1",
  "name": "USCorePatient",
  "title": "US Core Patient",
  "status": "active",
  "kind": "resource",
  "abstract": false,
  "type": "Patient",
  "baseDefinition": "http://hl7.org/fhir/StructureDefinition/Patient",
  "derivation": "constraint",
  "differential": {
    "element": [
      {
        "id": "Patient",
        "path": "Patient",
        "definition": "The patient resource"
      },
      {
        "id": "Patient.identifier",
        "path": "Patient.identifier",
        "min": 1,
        "max": "*",
        "type": [
          {
            "code": "Identifier"
          }
        ],
        "mustSupport": true,
        "binding": {
          "strength": "extensible",
          "valueSet": "http://hl7.org/fhir/ValueSet/identifier-type"
        }
      },
      {
        "id": "Patient.name",
        "path": "Patient.name",
        "min": 1,
        "max": "*",
        "type": [
          {
            "code": "HumanName"
          }
        ],
        "mustSupport": true
      },
      {
        "id": "Patient.gender",
        "path": "Patient.gender",
        "min": 1,
        "max": "1",
        "type": [
          {
            "code": "code"
          }
        ],
        "mustSupport": true,
        "binding": {
          "strength": "required",
          "valueSet": "http://hl7.org/fhir/ValueSet/administrative-gender"
        }
      },
      {
        "id": "Patient.birthDate",
        "path": "Patient.birthDate",
        "min": 1,
        "max": "1",
        "type": [
          {
            "code": "date"
          }
        ],
        "mustSupport": true
      }
    ]
  }
}
```

### Componentes Clave

#### 1. **Metadata**

```json
{
  "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
  "version": "3.1.1",
  "name": "USCorePatient",
  "title": "US Core Patient",
  "status": "active"
}
```

#### 2. **Tipo de Definición**

```json
{
  "kind": "resource",        // resource, complex-type, primitive-type, logical
  "abstract": false,         // ¿Es abstracto?
  "type": "Patient",         // Tipo de recurso
  "baseDefinition": "http://hl7.org/fhir/StructureDefinition/Patient",
  "derivation": "constraint" // constraint, specialization
}
```

#### 3. **Elementos (Differential)**

Cada elemento define un campo del recurso:

```json
{
  "id": "Patient.identifier",
  "path": "Patient.identifier",
  "min": 1,                    // Cardinalidad mínima
  "max": "*",                  // Cardinalidad máxima (* = sin límite)
  "type": [
    {
      "code": "Identifier"
    }
  ],
  "mustSupport": true,         // ¿Debe ser soportado?
  "binding": {
    "strength": "extensible",
    "valueSet": "http://hl7.org/fhir/ValueSet/identifier-type"
  }
}
```

### Cardinality (Cardinalidad)

Define cuántas veces puede aparecer un elemento:

| Min | Max | Significado | Ejemplo |
|-----|-----|------------|---------|
| 0 | 1 | Opcional, máximo 1 | `Patient.birthDate` |
| 1 | 1 | Obligatorio, exactamente 1 | `Patient.gender` (en US Core) |
| 0 | * | Opcional, múltiples | `Patient.name` |
| 1 | * | Obligatorio, al menos 1 | `Patient.identifier` (en US Core) |

**Ejemplo:**

```json
{
  "id": "Patient.identifier",
  "path": "Patient.identifier",
  "min": 1,    // Al menos 1 identificador
  "max": "*"   // Sin límite de identificadores
}
```

```json
{
  "id": "Patient.gender",
  "path": "Patient.gender",
  "min": 1,    // Obligatorio
  "max": "1"   // Exactamente 1
}
```

### MustSupport

Indica que un elemento **DEBE** ser soportado por implementadores:

```json
{
  "id": "Patient.identifier",
  "path": "Patient.identifier",
  "mustSupport": true  // Los servidores DEBEN soportar este campo
}
```

**Significado:**
- ✅ El servidor DEBE poder almacenar y recuperar este campo
- ✅ El servidor DEBE incluir este campo en búsquedas
- ✅ El cliente DEBE poder enviar este campo

### Constraints (Restricciones)

Definen reglas adicionales:

```json
{
  "id": "Patient.birthDate",
  "path": "Patient.birthDate",
  "constraint": [
    {
      "key": "us-core-1",
      "severity": "error",
      "human": "Birth date must be in the past",
      "expression": "birthDate < now()"
    }
  ]
}
```

### Ejemplo Completo: US Core Patient

```json
{
  "resourceType": "StructureDefinition",
  "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
  "name": "USCorePatient",
  "title": "US Core Patient",
  "status": "active",
  "kind": "resource",
  "type": "Patient",
  "baseDefinition": "http://hl7.org/fhir/StructureDefinition/Patient",
  "derivation": "constraint",
  "differential": {
    "element": [
      {
        "id": "Patient.identifier",
        "path": "Patient.identifier",
        "min": 1,
        "max": "*",
        "mustSupport": true,
        "slicing": {
          "discriminator": [
            {
              "type": "value",
              "path": "system"
            }
          ],
          "rules": "open"
        }
      },
      {
        "id": "Patient.identifier:ssn",
        "path": "Patient.identifier",
        "sliceName": "ssn",
        "min": 0,
        "max": "1",
        "mustSupport": true,
        "binding": {
          "strength": "required",
          "valueSet": "http://hl7.org/fhir/us/core/ValueSet/us-core-identifier-type"
        }
      },
      {
        "id": "Patient.name",
        "path": "Patient.name",
        "min": 1,
        "max": "*",
        "mustSupport": true
      },
      {
        "id": "Patient.gender",
        "path": "Patient.gender",
        "min": 1,
        "max": "1",
        "mustSupport": true,
        "binding": {
          "strength": "required",
          "valueSet": "http://hl7.org/fhir/ValueSet/administrative-gender"
        }
      },
      {
        "id": "Patient.birthDate",
        "path": "Patient.birthDate",
        "min": 1,
        "max": "1",
        "mustSupport": true
      }
    ]
  }
}
```

### Cómo Leer un StructureDefinition

**Paso 1: Identificar el tipo de recurso**
```
type: "Patient"
```

**Paso 2: Revisar elementos obligatorios (min >= 1)**
```
Patient.identifier (min: 1) - Obligatorio
Patient.name (min: 1) - Obligatorio
Patient.gender (min: 1) - Obligatorio
Patient.birthDate (min: 1) - Obligatorio
```

**Paso 3: Revisar elementos con mustSupport**
```
Todos los anteriores tienen mustSupport: true
```

**Paso 4: Revisar bindings**
```
Patient.gender → required binding a administrative-gender
Patient.identifier → extensible binding a identifier-type
```

**Paso 5: Crear un recurso válido**
```json
{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "identifier": [
    {
      "system": "http://example.com/mrn",
      "value": "12345"
    }
  ],
  "name": [
    {
      "given": ["John"],
      "family": "Doe"
    }
  ],
  "gender": "male",
  "birthDate": "1980-01-01"
}
```

---

## 📖 Implementation Guides (IGs)

### ¿Qué es un Implementation Guide?

Un **Implementation Guide** es una colección de StructureDefinitions, ValueSets, y ejemplos que definen cómo usar FHIR en un contexto específico.

Es como un "manual de implementación" para un dominio particular.

### Estructura de un IG

```
Implementation Guide
├── StructureDefinitions (Profiles)
│   ├── Patient Profile
│   ├── Observation Profile
│   └── Medication Profile
├── ValueSets
│   ├── Observation Categories
│   ├── Medication Codes
│   └── Gender Codes
├── CodeSystems
├── Examples
│   ├── Valid Patient
│   ├── Valid Observation
│   └── Invalid Observation
└── Documentation
    ├── Overview
    ├── Use Cases
    └── Implementation Notes
```

### US Core Implementation Guide

**US Core** es el IG más importante para implementadores en EE.UU.

**URL:** https://www.hl7.org/fhir/us/core/

**Versión actual:** 3.1.1 (compatible con FHIR 4.0.1)

#### Recursos Principales en US Core

| Recurso | Profile | Campos Obligatorios |
|---------|---------|-------------------|
| **Patient** | us-core-patient | identifier, name, gender, birthDate |
| **Observation (Lab)** | us-core-observation-lab | status, category, code, subject, effective, value |
| **Observation (Vital Signs)** | us-core-observation-vital-signs | status, category, code, subject, effective, value |
| **Medication** | us-core-medication | code |
| **MedicationRequest** | us-core-medicationrequest | status, intent, medication, subject, authoredOn |
| **Condition** | us-core-condition | clinicalStatus, verificationStatus, code, subject |
| **Encounter** | us-core-encounter | status, class, type, subject |
| **Practitioner** | us-core-practitioner | identifier, name |
| **Organization** | us-core-organization | name |

#### Ejemplo: US Core Patient

```json
{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    }
  ],
  "name": [
    {
      "use": "official",
      "family": "Doe",
      "given": ["John", "Michael"]
    }
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "555-1234",
      "use": "home"
    }
  ],
  "gender": "male",
  "birthDate": "1980-01-15",
  "address": [
    {
      "use": "home",
      "line": ["123 Main St"],
      "city": "Springfield",
      "state": "IL",
      "postalCode": "62701"
    }
  ]
}
```

#### Ejemplo: US Core Observation (Lab)

```json
{
  "resourceType": "Observation",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-observation-lab"]
  },
  "status": "final",
  "category": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/observation-category",
          "code": "laboratory"
        }
      ]
    }
  ],
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3",
        "display": "Hemoglobin [Mass/volume] in Blood"
      }
    ]
  },
  "subject": {
    "reference": "Patient/123"
  },
  "effectiveDateTime": "2024-02-01T10:30:00Z",
  "valueQuantity": {
    "value": 13.5,
    "unit": "g/dL",
    "system": "http://unitsofmeasure.org",
    "code": "g/dL"
  }
}
```

### IPA (International Patient Access) Implementation Guide

**IPA** es un IG internacional para acceso a datos de pacientes.

**URL:** https://www.hl7.org/fhir/uv/ipa/

**Recursos principales:**
- Patient
- Observation
- Medication
- MedicationRequest
- Condition
- Encounter
- Practitioner
- Organization

---

## ✅ Validación Contra Profiles

### ¿Qué es Validación?

**Validación** es el proceso de verificar que un recurso cumple con un profile específico.

### Operación $validate

La operación `$validate` verifica si un recurso es válido según un profile:

```bash
# Validar un Patient contra US Core
POST /fhir/Patient/$validate
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "identifier": [
    {
      "system": "http://example.com/mrn",
      "value": "12345"
    }
  ],
  "name": [
    {
      "family": "Doe",
      "given": ["John"]
    }
  ],
  "gender": "male",
  "birthDate": "1980-01-01"
}
```

**Respuesta válida:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": []
}
```

**Respuesta con errores:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {
        "text": "Patient.gender is required"
      },
      "expression": ["Patient.gender"]
    }
  ]
}
```

### Validación en Python

```python
import requests
import json

def validate_patient(patient_data, profile_url):
    """
    Valida un Patient contra un profile específico
    """
    # Agregar profile al recurso
    patient_data['meta'] = {
        'profile': [profile_url]
    }
    
    # Llamar a $validate
    url = "http://fhir-server.example.com/fhir/Patient/$validate"
    headers = {"Content-Type": "application/fhir+json"}
    
    response = requests.post(url, json=patient_data, headers=headers)
    outcome = response.json()
    
    # Procesar resultado
    if not outcome.get('issue'):
        print("✅ Recurso válido")
        return True
    else:
        print("❌ Errores encontrados:")
        for issue in outcome['issue']:
            severity = issue['severity']
            message = issue['details']['text']
            expression = issue.get('expression', ['N/A'])[0]
            print(f"  [{severity}] {expression}: {message}")
        return False

# Ejemplo
patient = {
    "resourceType": "Patient",
    "identifier": [
        {
            "system": "http://example.com/mrn",
            "value": "12345"
        }
    ],
    "name": [
        {
            "family": "Doe",
            "given": ["John"]
        }
    ],
    "gender": "male",
    "birthDate": "1980-01-01"
}

profile = "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"
validate_patient(patient, profile)
```

### Validación Local con FHIR Validator

```bash
# Descargar FHIR Validator
wget https://github.com/hapifhir/org.hl7.fhir.core/releases/download/5.6.0/validator_cli.jar

# Validar un archivo JSON
java -jar validator_cli.jar patient.json -profile http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient
```

---

## 🔧 Ejercicio Práctico: Validar Patient Contra US Core

### Objetivo

Crear un Patient válido según US Core y validarlo.

### Paso 1: Crear un Patient Válido

```python
import requests
import json

# Patient válido según US Core
valid_patient = {
    "resourceType": "Patient",
    "meta": {
        "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
    },
    "identifier": [
        {
            "system": "http://hospital.example.com/mrn",
            "value": "MRN123456"
        }
    ],
    "name": [
        {
            "use": "official",
            "family": "Doe",
            "given": ["John"]
        }
    ],
    "gender": "male",
    "birthDate": "1980-01-15"
}

print("Patient válido:")
print(json.dumps(valid_patient, indent=2))
```

### Paso 2: Validar el Patient

```python
def validate_against_profile(resource, profile_url, server_url):
    """
    Valida un recurso contra un profile
    """
    # Agregar profile
    resource['meta'] = {'profile': [profile_url]}
    
    # Llamar a $validate
    url = f"{server_url}/{resource['resourceType']}/$validate"
    headers = {"Content-Type": "application/fhir+json"}
    
    response = requests.post(url, json=resource, headers=headers)
    return response.json()

# Validar
server = "http://hapi.fhir.org/baseR4"
profile = "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"

outcome = validate_against_profile(valid_patient, profile, server)

# Mostrar resultado
if not outcome.get('issue'):
    print("✅ Patient válido según US Core")
else:
    print("❌ Errores encontrados:")
    for issue in outcome['issue']:
        print(f"  - {issue['details']['text']}")
```

### Paso 3: Crear un Patient Inválido

```python
# Patient inválido - falta gender
invalid_patient = {
    "resourceType": "Patient",
    "meta": {
        "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
    },
    "identifier": [
        {
            "system": "http://hospital.example.com/mrn",
            "value": "MRN123456"
        }
    ],
    "name": [
        {
            "family": "Doe",
            "given": ["John"]
        }
    ],
    # ❌ Falta gender (obligatorio en US Core)
    "birthDate": "1980-01-15"
}

# Validar
outcome = validate_against_profile(invalid_patient, profile, server)

print("❌ Errores encontrados:")
for issue in outcome['issue']:
    print(f"  - {issue['details']['text']}")
```

### Paso 4: Corregir y Revalidar

```python
# Corregir el Patient
invalid_patient['gender'] = 'male'

# Revalidar
outcome = validate_against_profile(invalid_patient, profile, server)

if not outcome.get('issue'):
    print("✅ Patient ahora es válido")
else:
    print("❌ Aún hay errores")
```

---

## 🐍 Ejemplos Prácticos en Python

### Ejemplo 1: Obtener CapabilityStatement

```python
import requests

def get_capability_statement(server_url):
    """
    Obtiene el CapabilityStatement de un servidor
    """
    url = f"{server_url}/metadata"
    response = requests.get(url)
    return response.json()

# Usar
server = "http://hapi.fhir.org/baseR4"
cap_stmt = get_capability_statement(server)

print(f"Servidor: {cap_stmt['software']['name']}")
print(f"Versión: {cap_stmt['software']['version']}")
print(f"FHIR Version: {cap_stmt['fhirVersion']}")
print("\nRecursos soportados:")

for resource in cap_stmt['rest'][0]['resource']:
    print(f"  - {resource['type']}")
    interactions = [i['code'] for i in resource['interaction']]
    print(f"    Interacciones: {', '.join(interactions)}")
```

### Ejemplo 2: Verificar si un Servidor Soporta un Recurso

```python
def supports_resource(server_url, resource_type):
    """
    Verifica si un servidor soporta un recurso específico
    """
    cap_stmt = get_capability_statement(server_url)
    
    for resource in cap_stmt['rest'][0]['resource']:
        if resource['type'] == resource_type:
            return True
    return False

# Usar
if supports_resource(server, "Patient"):
    print("✅ Servidor soporta Patient")
else:
    print("❌ Servidor NO soporta Patient")
```

### Ejemplo 3: Obtener Parámetros de Búsqueda Soportados

```python
def get_search_params(server_url, resource_type):
    """
    Obtiene los parámetros de búsqueda soportados para un recurso
    """
    cap_stmt = get_capability_statement(server_url)
    
    for resource in cap_stmt['rest'][0]['resource']:
        if resource['type'] == resource_type:
            params = resource.get('searchParam', [])
            return {p['name']: p['type'] for p in params}
    return {}

# Usar
params = get_search_params(server, "Patient")
print("Parámetros de búsqueda para Patient:")
for name, type_ in params.items():
    print(f"  - {name} ({type_})")
```

### Ejemplo 4: Validar Múltiples Recursos

```python
def validate_bundle(bundle, profile_map, server_url):
    """
    Valida todos los recursos en un Bundle
    
    profile_map: {resource_type: profile_url}
    """
    results = []
    
    for entry in bundle.get('entry', []):
        resource = entry['resource']
        resource_type = resource['resourceType']
        
        if resource_type in profile_map:
            profile = profile_map[resource_type]
            outcome = validate_against_profile(resource, profile, server_url)
            
            results.append({
                'resource': resource_type,
                'id': resource.get('id', 'N/A'),
                'valid': not outcome.get('issue'),
                'issues': outcome.get('issue', [])
            })
    
    return results

# Usar
bundle = {
    "resourceType": "Bundle",
    "type": "transaction",
    "entry": [
        {
            "resource": {
                "resourceType": "Patient",
                "identifier": [...],
                "name": [...],
                "gender": "male",
                "birthDate": "1980-01-01"
            }
        },
        {
            "resource": {
                "resourceType": "Observation",
                "status": "final",
                "code": {...},
                "subject": {"reference": "Patient/123"},
                "value": {...}
            }
        }
    ]
}

profile_map = {
    "Patient": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient",
    "Observation": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-observation-lab"
}

results = validate_bundle(bundle, profile_map, server)

for result in results:
    status = "✅" if result['valid'] else "❌"
    print(f"{status} {result['resource']} ({result['id']})")
    if result['issues']:
        for issue in result['issues']:
            print(f"   - {issue['details']['text']}")
```

---

## 📊 Comparación: CapabilityStatement vs StructureDefinition

| Aspecto | CapabilityStatement | StructureDefinition |
|--------|-------------------|-------------------|
| **Propósito** | Describe capacidades del servidor | Define estructura de un recurso |
| **Nivel** | Servidor | Recurso/Profile |
| **Contenido** | Recursos soportados, interacciones, búsqueda | Campos, cardinalidad, constraints |
| **Uso** | Descubrir qué puede hacer un servidor | Validar recursos contra profiles |
| **Ejemplo** | "Este servidor soporta Patient" | "Patient debe tener gender" |

---

## 🎯 Resumen de Conceptos

### CapabilityStatement
- ✅ Describe qué puede hacer un servidor FHIR
- ✅ Especifica recursos soportados
- ✅ Lista interacciones disponibles
- ✅ Define parámetros de búsqueda
- ✅ Se obtiene con GET /metadata

### StructureDefinition
- ✅ Define la estructura de un recurso
- ✅ Especifica campos obligatorios (min/max)
- ✅ Define constraints y restricciones
- ✅ Establece bindings a ValueSets
- ✅ Base para validación

### Implementation Guide
- ✅ Colección de profiles para un dominio
- ✅ Incluye StructureDefinitions, ValueSets, ejemplos
- ✅ Define cómo usar FHIR en un contexto específico
- ✅ Ejemplos: US Core, IPA, CARIN

### Validación
- ✅ Verifica que un recurso cumple con un profile
- ✅ Usa operación $validate
- ✅ Retorna OperationOutcome con errores/advertencias
- ✅ Puede ser local o remota

---

## 🧪 Verifica tu Comprensión

### Pregunta 1: CapabilityStatement

¿Cuál es el propósito principal de un CapabilityStatement?

A) Definir la estructura de un recurso Patient

B) Describir las capacidades y recursos soportados por un servidor FHIR

C) Validar que un recurso cumple con un profile

D) Especificar los códigos permitidos en un ValueSet

<details>
<summary>Respuesta correcta</summary>

**B) Describir las capacidades y recursos soportados por un servidor FHIR**

**Explicación:**

Un CapabilityStatement es como un "menú" del servidor. Describe:
- Qué recursos soporta (Patient, Observation, etc.)
- Qué interacciones permite (read, search, create, etc.)
- Qué parámetros de búsqueda soporta
- Qué profiles implementa

Se obtiene con: `GET /metadata`

```python
# Obtener CapabilityStatement
response = requests.get("http://server/fhir/metadata")
cap_stmt = response.json()

# Ver recursos soportados
for resource in cap_stmt['rest'][0]['resource']:
    print(resource['type'])
```

</details>

### Pregunta 2: StructureDefinition

¿Qué significa "min: 1, max: 1" en un elemento de StructureDefinition?

A) El elemento es opcional

B) El elemento puede aparecer 0 o 1 vez

C) El elemento es obligatorio y debe aparecer exactamente 1 vez

D) El elemento puede aparecer múltiples veces

<details>
<summary>Respuesta correcta</summary>

**C) El elemento es obligatorio y debe aparecer exactamente 1 vez**

**Explicación:**

La cardinalidad define cuántas veces puede aparecer un elemento:

| Min | Max | Significado |
|-----|-----|-----------|
| 0 | 1 | Opcional, máximo 1 |
| 1 | 1 | Obligatorio, exactamente 1 |
| 0 | * | Opcional, múltiples |
| 1 | * | Obligatorio, al menos 1 |

Ejemplo en US Core Patient:
```json
{
  "id": "Patient.gender",
  "path": "Patient.gender",
  "min": 1,    // Obligatorio
  "max": "1"   // Exactamente 1
}
```

</details>

### Pregunta 3: US Core Implementation Guide

¿Cuáles son los campos obligatorios en US Core Patient?

A) identifier, name, gender, birthDate

B) identifier, name, gender

C) name, gender, birthDate

D) identifier, gender, birthDate

<details>
<summary>Respuesta correcta</summary>

**A) identifier, name, gender, birthDate**

**Explicación:**

Según US Core Patient (StructureDefinition us-core-patient):

```json
{
  "identifier": {
    "min": 1,  // Obligatorio
    "max": "*"
  },
  "name": {
    "min": 1,  // Obligatorio
    "max": "*"
  },
  "gender": {
    "min": 1,  // Obligatorio
    "max": "1"
  },
  "birthDate": {
    "min": 1,  // Obligatorio
    "max": "1"
  }
}
```

Un Patient válido en US Core debe tener:
```json
{
  "resourceType": "Patient",
  "identifier": [...],  // Al menos 1
  "name": [...],        // Al menos 1
  "gender": "male",     // Obligatorio
  "birthDate": "1980-01-01"  // Obligatorio
}
```

</details>

### Pregunta 4: Validación

¿Qué operación FHIR se usa para validar un recurso contra un profile?

A) $search

B) $validate

C) $conformance

D) $check

<details>
<summary>Respuesta correcta</summary>

**B) $validate**

**Explicación:**

La operación `$validate` verifica si un recurso cumple con un profile:

```bash
POST /fhir/Patient/$validate
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "identifier": [...],
  "name": [...],
  "gender": "male",
  "birthDate": "1980-01-01"
}
```

Respuesta:
```json
{
  "resourceType": "OperationOutcome",
  "issue": []  // Vacío si es válido
}
```

En Python:
```python
url = "http://server/fhir/Patient/$validate"
response = requests.post(url, json=patient)
outcome = response.json()

if not outcome.get('issue'):
    print("✅ Válido")
```

</details>

### Pregunta 5: MustSupport

¿Qué significa que un elemento tenga "mustSupport: true" en un StructureDefinition?

A) El elemento es obligatorio

B) El servidor DEBE soportar este elemento (almacenar, recuperar, buscar)

C) El elemento no puede ser modificado

D) El elemento debe tener un valor específico

<details>
<summary>Respuesta correcta</summary>

**B) El servidor DEBE soportar este elemento (almacenar, recuperar, buscar)**

**Explicación:**

`mustSupport: true` significa:
- ✅ El servidor DEBE poder almacenar este campo
- ✅ El servidor DEBE poder recuperar este campo
- ✅ El servidor DEBE incluir este campo en búsquedas
- ✅ El cliente DEBE poder enviar este campo

Ejemplo en US Core Patient:
```json
{
  "id": "Patient.identifier",
  "path": "Patient.identifier",
  "mustSupport": true
}
```

Esto significa:
- El servidor DEBE soportar búsquedas por identifier
- El servidor DEBE poder almacenar múltiples identificadores
- El cliente DEBE poder enviar identificadores

Nota: `mustSupport` es diferente de `min: 1`:
- `min: 1` = Obligatorio en el recurso
- `mustSupport: true` = Servidor debe soportarlo

</details>

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Explicar qué es un CapabilityStatement
- [ ] Obtener el CapabilityStatement de un servidor
- [ ] Identificar recursos soportados en un servidor
- [ ] Entender la estructura de StructureDefinition
- [ ] Leer y interpretar cardinalidad (min/max)
- [ ] Entender mustSupport y constraints
- [ ] Explicar qué es un Implementation Guide
- [ ] Conocer los recursos principales en US Core
- [ ] Validar un recurso contra un profile
- [ ] Interpretar OperationOutcome de validación
- [ ] Crear recursos válidos según US Core
- [ ] Usar la operación $validate en Python

---

## 📝 Resumen de Conocimientos

### Conceptos Clave

| Concepto | Definición |
|----------|-----------|
| **CapabilityStatement** | Describe capacidades de un servidor FHIR |
| **StructureDefinition** | Define estructura de un recurso o profile |
| **Implementation Guide** | Colección de profiles para un dominio |
| **Cardinality** | Cuántas veces puede aparecer un elemento (min/max) |
| **MustSupport** | Servidor debe soportar este elemento |
| **Constraint** | Restricción adicional en un elemento |
| **Validación** | Verificar que un recurso cumple con un profile |
| **OperationOutcome** | Resultado de una operación (errores/advertencias) |

### Cardinalidad

| Min | Max | Significado |
|-----|-----|-----------|
| 0 | 1 | Opcional, máximo 1 |
| 1 | 1 | Obligatorio, exactamente 1 |
| 0 | * | Opcional, múltiples |
| 1 | * | Obligatorio, al menos 1 |

### Implementation Guides Principales

| IG | Propósito | URL |
|----|----------|-----|
| **US Core** | Estándar para EE.UU. | https://www.hl7.org/fhir/us/core/ |
| **IPA** | Acceso internacional a datos | https://www.hl7.org/fhir/uv/ipa/ |
| **CARIN** | Datos de seguros | https://www.hl7.org/fhir/us/carin-bb/ |

---

## 🔗 Recursos Adicionales

### Especificación FHIR Oficial

- [CapabilityStatement](https://www.hl7.org/fhir/capabilitystatement.html)
- [StructureDefinition](https://www.hl7.org/fhir/structuredefinition.html)
- [ImplementationGuide](https://www.hl7.org/fhir/implementationguide.html)
- [OperationOutcome](https://www.hl7.org/fhir/operationoutcome.html)

### Implementation Guides

- [US Core](https://www.hl7.org/fhir/us/core/)
- [IPA](https://www.hl7.org/fhir/uv/ipa/)
- [CARIN Blue Button](https://www.hl7.org/fhir/us/carin-bb/)

### Herramientas

- [FHIR Validator](https://www.hl7.org/fhir/validator.html)
- [FHIR Spec Browser](https://www.hl7.org/fhir/browse.html)
- [IG Publisher](https://github.com/HL7/fhir-ig-publisher)

---

## 🎓 Próximos Pasos

Felicidades por completar el **Módulo 8: Conformance e Implementation Guides**. 🎉

Has cubierto los temas principales de conformance y profiles que son esenciales para:
- ✅ Implementar servidores FHIR conformes
- ✅ Validar datos contra standards
- ✅ Trabajar con Implementation Guides
- ✅ Pasar el examen HL7 FHIR Foundational Implementer

### Recomendaciones Finales

1. **Practica validación**: Crea recursos y valídalos contra US Core
2. **Explora IGs**: Revisa la documentación de US Core y IPA
3. **Lee StructureDefinitions**: Entiende cómo leer profiles
4. **Implementa en tu proyecto**: Aplica estos conceptos en código real
5. **Revisa la especificación**: Consulta la especificación FHIR oficial

### Preparación para el Examen

Este módulo cubre aproximadamente el **100% del dominio "Conformance & Implementation Guides"** del examen HL7 FHIR Foundational Implementer.

Temas cubiertos:
- ✅ CapabilityStatement (10-15%)
- ✅ StructureDefinition y Profiles (10-15%)
- ✅ Implementation Guides (5-10%)
- ✅ Validación (5-10%)

**Puntuación esperada en el examen:** 10-15 preguntas sobre estos temas.

---

**¡Felicidades! Has completado el Módulo 8 de Conformance e Implementation Guides.** 🎉

Ahora estás listo para:
- ✅ Implementar servidores FHIR conformes
- ✅ Validar datos contra standards
- ✅ Trabajar con Implementation Guides
- ✅ **Presentar el examen HL7 FHIR Foundational Implementer**

**¡Buena suerte en tu certificación!** 🚀
