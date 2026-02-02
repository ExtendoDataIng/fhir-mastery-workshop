# 📚 Módulo 2: Fundamentos de FHIR

**⏱️ Duración:** 3 horas  
**📊 Nivel:** Principiante-Intermedio  
**🎯 Enfoque:** Estructura y arquitectura de FHIR

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender la arquitectura de FHIR (Resource → Profile → Implementation Guide)
- ✅ Explicar la estructura de un recurso FHIR
- ✅ Diferenciar entre `id` e `identifier`
- ✅ Comprender las referencias entre recursos
- ✅ Trabajar con recursos básicos (Patient, Practitioner, Organization)
- ✅ Usar la librería `fhir.resources` en Python
- ✅ Validar recursos FHIR

---

## 🏗️ Arquitectura de FHIR

### Niveles de Abstracción

FHIR se organiza en tres niveles jerárquicos:

```
┌─────────────────────────────────────────────────────────┐
│                  NIVEL 1: RECURSOS BASE                 │
│  (Patient, Encounter, Observation, Condition, etc.)     │
│  - Definición genérica                                  │
│  - Aplicable a múltiples contextos                      │
│  - Flexible y extensible                                │
└─────────────────────────────────────────────────────────┘
                            ▲
                            │
                            │ Restricción
                            │
┌─────────────────────────────────────────────────────────┐
│                  NIVEL 2: PERFILES (PROFILES)           │
│  (US Core Patient, IPS Medication, etc.)                │
│  - Restricción de un recurso base                       │
│  - Requisitos específicos de un contexto                │
│  - Define Must Support, cardinality, bindings           │
└─────────────────────────────────────────────────────────┘
                            ▲
                            │
                            │ Agrupación
                            │
┌─────────────────────────────────────────────────────────┐
│        NIVEL 3: GUÍAS DE IMPLEMENTACIÓN (IG)            │
│  (US Core, IPS, FHIR MedicationRequest, etc.)           │
│  - Conjunto de perfiles relacionados                    │
│  - Ejemplos y casos de uso                              │
│  - Documentación y mejores prácticas                    │
└─────────────────────────────────────────────────────────┘
```

### Ejemplo: Evolución de Patient

```
RECURSO BASE (FHIR Core)
├─ Patient
│  ├─ id: string
│  ├─ identifier: Identifier[]
│  ├─ name: HumanName[]
│  ├─ gender: code
│  ├─ birthDate: date
│  └─ ... (más elementos)
│
PERFIL (US Core)
├─ USCorePatient (restricción de Patient)
│  ├─ id: string (REQUIRED)
│  ├─ identifier: Identifier[] (REQUIRED, Must Support)
│  ├─ name: HumanName[] (REQUIRED, Must Support)
│  ├─ gender: code (REQUIRED, Must Support)
│  ├─ birthDate: date (REQUIRED, Must Support)
│  └─ ... (más restricciones)
│
GUÍA DE IMPLEMENTACIÓN (US Core IG)
├─ Perfiles relacionados
├─ Ejemplos de uso
├─ Casos de uso clínicos
└─ Mejores prácticas
```

---

## 📦 Estructura de un Recurso FHIR

### Elementos Comunes

Todo recurso FHIR tiene una estructura similar:

```json
{
  "resourceType": "Patient",
  "id": "12345",
  "meta": {
    "versionId": "1",
    "lastUpdated": "2024-01-31T10:00:00Z",
    "profile": [
      "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"
    ]
  },
  "text": {
    "status": "generated",
    "div": "<div xmlns=\"http://www.w3.org/1999/xhtml\">John Doe</div>"
  },
  "extension": [
    {
      "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-race",
      "valueCodeableConcept": {
        "coding": [
          {
            "system": "urn:oid:2.16.840.1.113883.6.238",
            "code": "2106-3",
            "display": "White"
          }
        ]
      }
    }
  ],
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
  "birthDate": "1980-05-15"
}
```

### Elementos Especiales

| Elemento | Propósito | Obligatorio |
|----------|----------|------------|
| `resourceType` | Tipo de recurso | ✅ Sí |
| `id` | Identificador único del servidor | ❌ No (asignado por servidor) |
| `meta` | Metadatos (versión, perfil, etc.) | ❌ No |
| `text` | Representación legible en HTML | ❌ No |
| `extension` | Extensiones personalizadas | ❌ No |
| `identifier` | Identificadores externos | ❌ No |
| Elementos clínicos | Datos específicos del recurso | Depende del perfil |

---

## 🆔 `id` vs `identifier`

### `id` - Identificador del Servidor

```json
{
  "resourceType": "Patient",
  "id": "12345",
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    }
  ]
}
```

**Características:**
- Asignado por el servidor FHIR
- Único dentro del servidor
- Usado en URLs: `/Patient/12345`
- Puede cambiar si se migra a otro servidor
- No tiene significado clínico

**Ejemplo de URL:**
```
GET /fhir/Patient/12345
```

### `identifier` - Identificador Externo

**Características:**
- Asignado por sistemas externos
- Puede ser múltiple (MRN, SSN, etc.)
- Tiene significado clínico
- Persiste entre sistemas
- Incluye `system` (namespace) y `value`

**Ejemplo:**
```json
{
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456",
      "type": {
        "coding": [
          {
            "system": "http://terminology.hl7.org/CodeSystem/v2-0203",
            "code": "MR",
            "display": "Medical Record Number"
          }
        ]
      }
    },
    {
      "system": "http://insurance.example.com/policy",
      "value": "POL987654"
    }
  ]
}
```

### Búsqueda por Identifier

```bash
# Buscar por MRN
GET /fhir/Patient?identifier=http://hospital.example.com/mrn|MRN123456

# Buscar por SSN
GET /fhir/Patient?identifier=http://hl7.org/fhir/sid/us-ssn|123-45-6789
```

---

## 🔗 Referencias entre Recursos

### Tipos de Referencias

#### 1. Referencia Simple

```json
{
  "resourceType": "Encounter",
  "id": "enc-001",
  "subject": {
    "reference": "Patient/patient-001",
    "display": "John Doe"
  }
}
```

**Características:**
- Referencia a otro recurso
- Incluye `reference` (URL relativa o absoluta)
- Incluye `display` (texto legible, opcional)
- Resuelve a un único recurso

#### 2. Referencia Condicional

```json
{
  "resourceType": "Observation",
  "id": "obs-001",
  "subject": {
    "reference": "Patient?identifier=http://hospital.example.com/mrn|MRN123456"
  }
}
```

**Características:**
- Usa parámetros de búsqueda
- Útil cuando no se conoce el `id` del servidor
- Resuelve a un recurso basado en criterios

#### 3. Referencia Lógica

```json
{
  "resourceType": "Observation",
  "id": "obs-001",
  "subject": {
    "identifier": {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    }
  }
}
```

**Características:**
- Usa `identifier` en lugar de `reference`
- No requiere conocer el `id` del servidor
- Útil para sistemas desacoplados

### Cardinality en Referencias

```json
{
  "resourceType": "Encounter",
  "subject": {
    "reference": "Patient/patient-001"
  },
  "participant": [
    {
      "individual": {
        "reference": "Practitioner/doc-001"
      }
    },
    {
      "individual": {
        "reference": "Practitioner/doc-002"
      }
    }
  ]
}
```

| Elemento | Cardinality | Significado |
|----------|------------|-----------|
| `subject` | 1..1 | Exactamente uno |
| `participant` | 0..* | Cero o más |
| `reasonReference` | 0..* | Cero o más |

---

## 👤 Recursos Básicos

### 1. Patient (Paciente)

```json
{
  "resourceType": "Patient",
  "id": "patient-001",
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    },
    {
      "system": "http://hl7.org/fhir/sid/us-ssn",
      "value": "123-45-6789"
    }
  ],
  "name": [
    {
      "use": "official",
      "family": "García",
      "given": ["Juan", "Carlos"]
    },
    {
      "use": "nickname",
      "given": ["Johnny"]
    }
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "+34-91-123-4567",
      "use": "home"
    },
    {
      "system": "email",
      "value": "juan@example.com"
    }
  ],
  "gender": "male",
  "birthDate": "1980-05-15",
  "address": [
    {
      "use": "home",
      "type": "both",
      "text": "Calle Principal 123, Madrid, 28001, España",
      "line": ["Calle Principal 123"],
      "city": "Madrid",
      "postalCode": "28001",
      "country": "ES"
    }
  ],
  "maritalStatus": {
    "coding": [
      {
        "system": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus",
        "code": "M",
        "display": "Married"
      }
    ]
  },
  "contact": [
    {
      "relationship": [
        {
          "coding": [
            {
              "system": "http://terminology.hl7.org/CodeSystem/v2-0131",
              "code": "N",
              "display": "Next-of-kin"
            }
          ]
        }
      ],
      "name": {
        "family": "García",
        "given": ["María"]
      },
      "telecom": [
        {
          "system": "phone",
          "value": "+34-91-987-6543"
        }
      ]
    }
  ],
  "communication": [
    {
      "language": {
        "coding": [
          {
            "system": "urn:ietf:bcp:47",
            "code": "es-ES",
            "display": "Spanish (Spain)"
          }
        ]
      },
      "preferred": true
    }
  ]
}
```

**Elementos Clave:**
- `identifier`: Múltiples identificadores (MRN, SSN, etc.)
- `name`: Múltiples nombres (oficial, apodo, etc.)
- `telecom`: Contacto (teléfono, email)
- `gender`: Género (male, female, other, unknown)
- `birthDate`: Fecha de nacimiento
- `address`: Dirección(es)
- `contact`: Contactos de emergencia
- `communication`: Idiomas

### 2. Practitioner (Profesional de Salud)

```json
{
  "resourceType": "Practitioner",
  "id": "doc-001",
  "identifier": [
    {
      "system": "http://hospital.example.com/npi",
      "value": "1234567890"
    },
    {
      "system": "http://colegio-medicos.es/colegiado",
      "value": "280123456"
    }
  ],
  "name": [
    {
      "use": "official",
      "family": "López",
      "given": ["María"],
      "prefix": ["Dr."]
    }
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "+34-91-555-1234",
      "use": "work"
    },
    {
      "system": "email",
      "value": "maria.lopez@hospital.example.com"
    }
  ],
  "address": [
    {
      "use": "work",
      "line": ["Calle Hospital 456"],
      "city": "Madrid",
      "postalCode": "28002",
      "country": "ES"
    }
  ],
  "gender": "female",
  "birthDate": "1975-03-20",
  "qualification": [
    {
      "identifier": [
        {
          "system": "http://colegio-medicos.es/licencia",
          "value": "LIC123456"
        }
      ],
      "code": {
        "coding": [
          {
            "system": "http://terminology.hl7.org/CodeSystem/v2-0360",
            "code": "MD",
            "display": "Doctor of Medicine"
          }
        ]
      },
      "issuer": {
        "reference": "Organization/colegio-medicos"
      },
      "period": {
        "start": "2000-06-15"
      }
    }
  ],
  "communication": [
    {
      "coding": [
        {
          "system": "urn:ietf:bcp:47",
          "code": "es-ES"
        }
      ]
    },
    {
      "coding": [
        {
          "system": "urn:ietf:bcp:47",
          "code": "en-US"
        }
      ]
    }
  ]
}
```

**Elementos Clave:**
- `identifier`: NPI, colegiado, licencia
- `name`: Nombre del profesional
- `telecom`: Contacto
- `qualification`: Credenciales y licencias
- `communication`: Idiomas

### 3. Organization (Organización)

```json
{
  "resourceType": "Organization",
  "id": "org-001",
  "identifier": [
    {
      "system": "http://hospital.example.com/facility-id",
      "value": "FAC001"
    },
    {
      "system": "http://hl7.org/fhir/sid/us-npi",
      "value": "1234567890"
    }
  ],
  "active": true,
  "type": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/organization-type",
          "code": "prov",
          "display": "Healthcare Provider"
        }
      ]
    }
  ],
  "name": "Hospital Central de Madrid",
  "alias": [
    "HCM",
    "Central Hospital"
  ],
  "telecom": [
    {
      "system": "phone",
      "value": "+34-91-123-4567",
      "use": "work"
    },
    {
      "system": "email",
      "value": "info@hospital.example.com"
    }
  ],
  "address": [
    {
      "use": "work",
      "type": "both",
      "text": "Avenida Complutense 40, Madrid, 28040, España",
      "line": ["Avenida Complutense 40"],
      "city": "Madrid",
      "postalCode": "28040",
      "country": "ES"
    }
  ],
  "partOf": {
    "reference": "Organization/health-system-001",
    "display": "Madrid Health System"
  },
  "contact": [
    {
      "purpose": {
        "coding": [
          {
            "system": "http://terminology.hl7.org/CodeSystem/contactentity-type",
            "code": "ADMIN",
            "display": "Administrative"
          }
        ]
      },
      "name": {
        "family": "García",
        "given": ["Carlos"]
      },
      "telecom": [
        {
          "system": "phone",
          "value": "+34-91-555-5555"
        }
      ]
    }
  ]
}
```

**Elementos Clave:**
- `identifier`: Identificadores de la organización
- `name`: Nombre oficial
- `type`: Tipo de organización
- `address`: Dirección
- `partOf`: Organización padre (si aplica)
- `contact`: Contactos administrativos

---

## 🐍 Trabajar con FHIR en Python

### Instalación

```bash
pip install fhir.resources
```

### Crear un Recurso Patient

```python
from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier
from fhir.resources.contactpoint import ContactPoint
from fhir.resources.address import Address

# Crear un paciente
patient = Patient(
    id="patient-001",
    identifier=[
        Identifier(
            system="http://hospital.example.com/mrn",
            value="MRN123456"
        )
    ],
    name=[
        HumanName(
            use="official",
            family="García",
            given=["Juan"]
        )
    ],
    gender="male",
    birthDate="1980-05-15",
    telecom=[
        ContactPoint(
            system="phone",
            value="+34-91-123-4567"
        )
    ],
    address=[
        Address(
            use="home",
            city="Madrid",
            country="ES"
        )
    ]
)

# Convertir a JSON
import json
patient_json = patient.dict(by_alias=True, exclude_none=True)
print(json.dumps(patient_json, indent=2))
```

### Crear un Recurso Practitioner

```python
from fhir.resources.practitioner import Practitioner
from fhir.resources.practitionerqualification import PractitionerQualification
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding

# Crear un profesional
practitioner = Practitioner(
    id="doc-001",
    identifier=[
        Identifier(
            system="http://hospital.example.com/npi",
            value="1234567890"
        )
    ],
    name=[
        HumanName(
            use="official",
            family="López",
            given=["María"],
            prefix=["Dr."]
        )
    ],
    gender="female",
    birthDate="1975-03-20",
    qualification=[
        PractitionerQualification(
            code=CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/v2-0360",
                        code="MD",
                        display="Doctor of Medicine"
                    )
                ]
            )
        )
    ]
)

# Convertir a JSON
practitioner_json = practitioner.dict(by_alias=True, exclude_none=True)
print(json.dumps(practitioner_json, indent=2))
```

### Crear un Recurso Organization

```python
from fhir.resources.organization import Organization

# Crear una organización
organization = Organization(
    id="org-001",
    identifier=[
        Identifier(
            system="http://hospital.example.com/facility-id",
            value="FAC001"
        )
    ],
    active=True,
    type=[
        CodeableConcept(
            coding=[
                Coding(
                    system="http://terminology.hl7.org/CodeSystem/organization-type",
                    code="prov",
                    display="Healthcare Provider"
                )
            ]
        )
    ],
    name="Hospital Central de Madrid",
    telecom=[
        ContactPoint(
            system="phone",
            value="+34-91-123-4567"
        )
    ],
    address=[
        Address(
            use="work",
            city="Madrid",
            country="ES"
        )
    ]
)

# Convertir a JSON
org_json = organization.dict(by_alias=True, exclude_none=True)
print(json.dumps(org_json, indent=2))
```

### Parsear JSON a Recurso

```python
import json
from fhir.resources.patient import Patient

# JSON como string
patient_json_str = '''
{
  "resourceType": "Patient",
  "id": "patient-001",
  "name": [
    {
      "use": "official",
      "family": "García",
      "given": ["Juan"]
    }
  ],
  "gender": "male",
  "birthDate": "1980-05-15"
}
'''

# Parsear a objeto Python
patient_dict = json.loads(patient_json_str)
patient = Patient(**patient_dict)

# Acceder a propiedades
print(f"Nombre: {patient.name[0].given[0]} {patient.name[0].family}")
print(f"Género: {patient.gender}")
print(f"Fecha de nacimiento: {patient.birthDate}")
```

### Validación Básica

```python
from fhir.resources.patient import Patient

# Crear paciente con datos incompletos
patient = Patient(
    id="patient-001",
    name=[
        HumanName(
            family="García"
        )
    ]
)

# Validar
try:
    patient.validate()
    print("Paciente válido")
except Exception as e:
    print(f"Error de validación: {e}")

# Acceder a elementos
print(f"ID: {patient.id}")
print(f"Nombre: {patient.name[0].family}")
```

---

## 📊 Tipos de Datos FHIR

### Tipos Primitivos

| Tipo | Ejemplo | Descripción |
|------|---------|-----------|
| `string` | "Juan García" | Texto |
| `boolean` | true/false | Booleano |
| `integer` | 42 | Número entero |
| `decimal` | 98.6 | Número decimal |
| `date` | "1980-05-15" | Fecha (YYYY-MM-DD) |
| `dateTime` | "2024-01-31T10:00:00Z" | Fecha y hora |
| `time` | "14:30:00" | Hora |
| `code` | "male" | Código (enum) |
| `uri` | "http://example.com" | URI |
| `url` | "https://example.com" | URL |
| `canonical` | "http://hl7.org/fhir/StructureDefinition/Patient" | URL canónica |
| `base64Binary` | "aGVsbG8=" | Datos binarios codificados |

### Tipos Complejos

#### CodeableConcept

```json
{
  "coding": [
    {
      "system": "http://snomed.info/sct",
      "code": "59621000",
      "display": "Essential hypertension"
    },
    {
      "system": "http://hl7.org/fhir/sid/icd-10-cm",
      "code": "I10",
      "display": "Essential (primary) hypertension"
    }
  ],
  "text": "Hipertensión esencial"
}
```

#### Quantity

```json
{
  "value": 98.6,
  "unit": "Fahrenheit",
  "system": "http://unitsofmeasure.org",
  "code": "[degF]"
}
```

#### Period

```json
{
  "start": "2024-01-01T00:00:00Z",
  "end": "2024-12-31T23:59:59Z"
}
```

#### Range

```json
{
  "low": {
    "value": 13.5,
    "unit": "g/dL"
  },
  "high": {
    "value": 17.5,
    "unit": "g/dL"
  }
}
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Confundir `id` e `identifier`

**Incorrecto:**
```python
patient = Patient(
    identifier="MRN123456"  # ❌ identifier debe ser una lista
)
```

**Correcto:**
```python
patient = Patient(
    id="patient-001",  # ID del servidor
    identifier=[
        Identifier(
            system="http://hospital.example.com/mrn",
            value="MRN123456"
        )
    ]
)
```

### ❌ Error 2: Olvidar `resourceType`

**Incorrecto:**
```json
{
  "id": "patient-001",
  "name": "John Doe"
}
```

**Correcto:**
```json
{
  "resourceType": "Patient",
  "id": "patient-001",
  "name": [
    {
      "family": "Doe",
      "given": ["John"]
    }
  ]
}
```

### ❌ Error 3: Usar strings en lugar de objetos complejos

**Incorrecto:**
```python
patient = Patient(
    name="John Doe"  # ❌ name debe ser HumanName[]
)
```

**Correcto:**
```python
patient = Patient(
    name=[
        HumanName(
            family="Doe",
            given=["John"]
        )
    ]
)
```

### ❌ Error 4: No incluir `system` en identificadores

**Incorrecto:**
```json
{
  "identifier": [
    {
      "value": "MRN123456"
    }
  ]
}
```

**Correcto:**
```json
{
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    }
  ]
}
```

### ❌ Error 5: Referencias circulares

**Incorrecto:**
```json
{
  "resourceType": "Patient",
  "id": "patient-001",
  "generalPractitioner": [
    {
      "reference": "Patient/patient-001"  # ❌ Referencia a sí mismo
    }
  ]
}
```

**Correcto:**
```json
{
  "resourceType": "Patient",
  "id": "patient-001",
  "generalPractitioner": [
    {
      "reference": "Practitioner/doc-001"
    }
  ]
}
```

---

## 🔄 Versionado de Recursos

### ¿Por qué es importante el versionado?

En sistemas de salud, es crítico rastrear cuándo y cómo cambian los datos. FHIR proporciona mecanismos integrados para versionar recursos, permitiendo:

- **Auditoría**: Saber quién cambió qué y cuándo
- **Concurrencia**: Evitar conflictos cuando múltiples sistemas actualizan el mismo recurso
- **Recuperación**: Acceder a versiones anteriores si es necesario
- **Integridad**: Garantizar que los cambios se apliquen correctamente

### Elementos de Versionado

#### `meta.versionId`

Identificador único de la versión actual del recurso. Cada vez que se actualiza un recurso, el servidor incrementa este valor.

```json
{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {
    "versionId": "3",
    "lastUpdated": "2024-01-31T14:30:00Z"
  },
  "name": [
    {
      "family": "García",
      "given": ["Juan"]
    }
  ]
}
```

**Características:**
- Asignado por el servidor
- Incrementa con cada actualización
- Permite rastrear el historial de cambios
- Puede ser usado para validar que no ha habido cambios entre lecturas

#### `meta.lastUpdated`

Timestamp de cuándo se actualizó por última vez el recurso.

```json
{
  "meta": {
    "versionId": "3",
    "lastUpdated": "2024-01-31T14:30:00Z"
  }
}
```

**Características:**
- Formato ISO 8601 con zona horaria
- Actualizado automáticamente por el servidor
- Útil para auditoría y sincronización

### Control de Concurrencia con ETags

FHIR usa ETags (HTTP headers) para implementar **optimistic locking**, evitando conflictos cuando múltiples clientes actualizan el mismo recurso.

#### Flujo de Actualización Segura

**1. Leer el recurso:**
```bash
GET /fhir/Patient/patient-001
```

**Respuesta con ETag:**
```
HTTP/1.1 200 OK
ETag: W/"3"
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {
    "versionId": "3",
    "lastUpdated": "2024-01-31T14:30:00Z"
  },
  "name": [
    {
      "family": "García",
      "given": ["Juan"]
    }
  ]
}
```

**2. Actualizar con validación:**
```bash
PUT /fhir/Patient/patient-001
If-Match: W/"3"
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {
    "versionId": "3",
    "lastUpdated": "2024-01-31T14:30:00Z"
  },
  "name": [
    {
      "family": "García",
      "given": ["Juan Carlos"]
    }
  ]
}
```

**3. Respuesta exitosa:**
```
HTTP/1.1 200 OK
ETag: W/"4"
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {
    "versionId": "4",
    "lastUpdated": "2024-01-31T15:00:00Z"
  },
  "name": [
    {
      "family": "García",
      "given": ["Juan Carlos"]
    }
  ]
}
```

**4. Si hay conflicto (otro cliente actualizó primero):**
```
HTTP/1.1 412 Precondition Failed
Content-Type: application/fhir+json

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

### Acceso al Historial de Versiones

FHIR permite acceder al historial completo de un recurso:

```bash
# Obtener todas las versiones
GET /fhir/Patient/patient-001/_history

# Obtener una versión específica
GET /fhir/Patient/patient-001/_history/2

# Obtener el historial de todos los pacientes
GET /fhir/Patient/_history
```

### Ejemplo Completo en Python

```python
import requests
import json

# URL del servidor FHIR
base_url = "https://fhir.example.com"

# 1. Leer el recurso
response = requests.get(f"{base_url}/Patient/patient-001")
patient = response.json()
etag = response.headers.get("ETag")

print(f"Versión actual: {patient['meta']['versionId']}")
print(f"ETag: {etag}")

# 2. Modificar el recurso
patient['name'][0]['given'] = ["Juan Carlos"]

# 3. Actualizar con validación de versión
headers = {
    "Content-Type": "application/fhir+json",
    "If-Match": etag
}

response = requests.put(
    f"{base_url}/Patient/patient-001",
    json=patient,
    headers=headers
)

if response.status_code == 200:
    updated_patient = response.json()
    print(f"Actualización exitosa")
    print(f"Nueva versión: {updated_patient['meta']['versionId']}")
    print(f"Nuevo ETag: {response.headers.get('ETag')}")
elif response.status_code == 412:
    print("Conflicto: El recurso fue modificado por otro cliente")
    print("Reintenta leyendo la versión más reciente")
```

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Explicar los 3 niveles de la arquitectura FHIR
- [ ] Describir la estructura de un recurso FHIR
- [ ] Diferenciar entre `id` e `identifier`
- [ ] Entender las referencias entre recursos
- [ ] Crear un recurso Patient en Python
- [ ] Crear un recurso Practitioner en Python
- [ ] Crear un recurso Organization en Python
- [ ] Parsear JSON a objetos FHIR
- [ ] Validar recursos FHIR
- [ ] Identificar errores comunes en recursos

---

## 📝 Resumen de Conocimientos

### Conceptos Clave

| Concepto | Definición |
|----------|-----------|
| **Recurso** | Unidad modular de información en FHIR |
| **Perfil** | Restricción de un recurso para un contexto específico |
| **IG** | Guía de implementación con perfiles y ejemplos |
| **id** | Identificador único asignado por el servidor |
| **identifier** | Identificador externo con namespace |
| **Referencia** | Enlace a otro recurso |
| **Cardinality** | Número mínimo y máximo de elementos |
| **Must Support** | Elemento que debe ser soportado por implementaciones |

### Recursos Básicos

| Recurso | Propósito |
|---------|----------|
| `Patient` | Datos demográficos del paciente |
| `Practitioner` | Información del profesional de salud |
| `Organization` | Institución de salud |
| `PractitionerRole` | Rol de un profesional en una organización |
| `Location` | Ubicación física |

### Tipos de Datos Comunes

| Tipo | Uso |
|------|-----|
| `CodeableConcept` | Conceptos clínicos con múltiples codificaciones |
| `Coding` | Código individual |
| `Quantity` | Valor con unidad |
| `Period` | Rango de tiempo |
| `HumanName` | Nombre de persona |
| `ContactPoint` | Teléfono, email, etc. |
| `Address` | Dirección |

---

## 🔗 Recursos Adicionales

- [FHIR Patient Resource](https://www.hl7.org/fhir/patient.html)
- [FHIR Practitioner Resource](https://www.hl7.org/fhir/practitioner.html)
- [FHIR Organization Resource](https://www.hl7.org/fhir/organization.html)
- [fhir.resources Python Library](https://github.com/nazrulworld/fhir.resources)
- [FHIR Data Types](https://www.hl7.org/fhir/datatypes.html)

---

**¡Felicidades! Has completado el Módulo 2 de Fundamentos de FHIR.** 🎉

Ahora estás listo para el **Módulo 3: Recursos y Modelado de Datos**, donde aprenderás sobre cardinality, Must Support, extensiones y terminologías.

---

## 🎯 Verifica tu Comprensión

Responde las siguientes preguntas para evaluar tu dominio de los conceptos del módulo:

<details>
<summary><strong>Pregunta 1: ¿Cuál es la diferencia fundamental entre `id` e `identifier`?</strong></summary>

**Respuesta:**

- **`id`**: Identificador único asignado por el servidor FHIR. Es único dentro del servidor, usado en URLs (`/Patient/12345`), y puede cambiar si el recurso se migra a otro servidor. No tiene significado clínico.

- **`identifier`**: Identificador externo asignado por sistemas externos (hospital, aseguradora, etc.). Puede haber múltiples identificadores, tiene significado clínico, persiste entre sistemas, e incluye `system` (namespace) y `value`.

**Ejemplo:**
```json
{
  "id": "patient-001",
  "identifier": [
    {
      "system": "http://hospital.example.com/mrn",
      "value": "MRN123456"
    }
  ]
}
```

</details>

<details>
<summary><strong>Pregunta 2: ¿Cuáles son los tres tipos de referencias entre recursos en FHIR?</strong></summary>

**Respuesta:**

1. **Referencia Simple**: Usa `reference` con la URL del recurso
   ```json
   {
     "subject": {
       "reference": "Patient/patient-001",
       "display": "John Doe"
     }
   }
   ```

2. **Referencia Condicional**: Usa parámetros de búsqueda
   ```json
   {
     "subject": {
       "reference": "Patient?identifier=http://hospital.example.com/mrn|MRN123456"
     }
   }
   ```

3. **Referencia Lógica**: Usa `identifier` en lugar de `reference`
   ```json
   {
     "subject": {
       "identifier": {
         "system": "http://hospital.example.com/mrn",
         "value": "MRN123456"
       }
     }
   }
   ```

</details>

<details>
<summary><strong>Pregunta 3: ¿Qué significa la cardinality `0..*` en un elemento FHIR?</strong></summary>

**Respuesta:**

La cardinality `0..*` significa que el elemento es **opcional** (mínimo 0) y puede aparecer **múltiples veces** (máximo ilimitado).

**Ejemplos:**
- `identifier: 0..*` → Un paciente puede tener cero o más identificadores
- `name: 0..*` → Un paciente puede tener cero o más nombres
- `participant: 0..*` → Un encuentro puede tener cero o más participantes

**Otras cardinalidades comunes:**
- `1..1` → Exactamente uno (obligatorio, único)
- `0..1` → Cero o uno (opcional, único)
- `1..*` → Uno o más (obligatorio, múltiple)

</details>

<details>
<summary><strong>Pregunta 4: ¿Cuál es el propósito de `meta.versionId` y cómo se usa en control de concurrencia?</strong></summary>

**Respuesta:**

**Propósito de `meta.versionId`:**
- Rastrear la versión actual del recurso
- Incrementa con cada actualización
- Permite auditoría y recuperación de versiones anteriores
- Facilita el control de concurrencia

**Control de concurrencia con ETags:**

El servidor usa ETags (basados en `versionId`) para implementar **optimistic locking**:

1. Cliente lee el recurso y obtiene `ETag: W/"3"`
2. Cliente intenta actualizar con `If-Match: W/"3"`
3. Si nadie más actualizó el recurso, la actualización es exitosa y `versionId` incrementa a `4`
4. Si otro cliente actualizó primero, el servidor responde con `412 Precondition Failed`

**Ejemplo:**
```bash
# Leer
GET /fhir/Patient/patient-001
# Respuesta: ETag: W/"3"

# Actualizar con validación
PUT /fhir/Patient/patient-001
If-Match: W/"3"
# Si exitoso: ETag: W/"4"
# Si conflicto: 412 Precondition Failed
```

</details>

<details>
<summary><strong>Pregunta 5: ¿Cuál es la relación entre Recursos, Perfiles e Implementation Guides en la arquitectura de FHIR?</strong></summary>

**Respuesta:**

FHIR se organiza en tres niveles jerárquicos:

1. **Recursos Base (Nivel 1)**: Definiciones genéricas y flexibles
   - Ejemplo: `Patient` (recurso base de FHIR)
   - Aplicable a múltiples contextos
   - Flexible y extensible

2. **Perfiles (Nivel 2)**: Restricciones de recursos base para contextos específicos
   - Ejemplo: `USCorePatient` (restricción de `Patient` para EE.UU.)
   - Define requisitos específicos (Must Support, cardinality, bindings)
   - Más restrictivo que el recurso base

3. **Implementation Guides (Nivel 3)**: Conjunto de perfiles relacionados
   - Ejemplo: `US Core IG` (agrupa múltiples perfiles)
   - Incluye ejemplos, casos de uso, documentación
   - Proporciona mejores prácticas

**Flujo:**
```
Recurso Base (Patient)
    ↓ Restricción
Perfil (USCorePatient)
    ↓ Agrupación
Implementation Guide (US Core IG)
```

</details>
