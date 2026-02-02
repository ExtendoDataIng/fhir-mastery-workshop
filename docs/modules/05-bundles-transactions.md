# 📚 Módulo 5: Bundles, Transacciones y Operaciones

**⏱️ Duración:** 2 horas  
**📊 Nivel:** Intermedio-Avanzado  
**🎯 Enfoque:** Trabajar con múltiples recursos y operaciones especiales

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender tipos de Bundle
- ✅ Diferenciar entre transacciones y lotes
- ✅ Usar referencias temporales (urn:uuid:)
- ✅ Implementar operaciones condicionales
- ✅ Usar operaciones especiales ($validate, $everything)
- ✅ Crear bundles de transacción en Python

---

## 📦 Tipos de Bundle

### 1. Bundle de Búsqueda (searchset)

Resultado de una búsqueda:

```json
{
  "resourceType": "Bundle",
  "type": "searchset",
  "total": 42,
  "link": [
    {
      "relation": "self",
      "url": "http://fhir-server.example.com/fhir/Patient?name=García"
    }
  ],
  "entry": [
    {
      "fullUrl": "http://fhir-server.example.com/fhir/Patient/patient-001",
      "resource": {
        "resourceType": "Patient",
        "id": "patient-001",
        ...
      },
      "search": {
        "mode": "match",
        "score": 1.0
      }
    }
  ]
}
```

### 2. Bundle de Documento (document)

Documento clínico completo:

```json
{
  "resourceType": "Bundle",
  "type": "document",
  "entry": [
    {
      "resource": {
        "resourceType": "Composition",
        "id": "comp-001",
        "type": {
          "coding": [
            {
              "system": "http://loinc.org",
              "code": "34133-9",
              "display": "Summary of episode note"
            }
          ]
        },
        "section": [...]
      }
    },
    {
      "resource": {
        "resourceType": "Patient",
        "id": "patient-001",
        ...
      }
    }
  ]
}
```

### 3. Bundle de Mensaje (message)

Mensaje clínico:

```json
{
  "resourceType": "Bundle",
  "type": "message",
  "entry": [
    {
      "resource": {
        "resourceType": "MessageHeader",
        "id": "msg-001",
        "eventCoding": {
          "system": "http://example.com/fhir/message-events",
          "code": "patient-admission"
        },
        "destination": [
          {
            "name": "Receiving System",
            "endpoint": "http://receiving-system.example.com"
          }
        ],
        "source": {
          "name": "Sending System",
          "endpoint": "http://sending-system.example.com"
        }
      }
    },
    {
      "resource": {
        "resourceType": "Patient",
        "id": "patient-001",
        ...
      }
    }
  ]
}
```

### 4. Bundle de Transacción (transaction)

Múltiples operaciones en una sola solicitud:

```json
{
  "resourceType": "Bundle",
  "type": "transaction",
  "entry": [
    {
      "fullUrl": "urn:uuid:patient-001",
      "resource": {
        "resourceType": "Patient",
        "name": [
          {
            "family": "García",
            "given": ["Juan"]
          }
        ]
      },
      "request": {
        "method": "POST",
        "url": "Patient"
      }
    },
    {
      "fullUrl": "urn:uuid:encounter-001",
      "resource": {
        "resourceType": "Encounter",
        "subject": {
          "reference": "urn:uuid:patient-001"
        }
      },
      "request": {
        "method": "POST",
        "url": "Encounter"
      }
    }
  ]
}
```

### 5. Bundle de Lote (batch)

Similar a transacción pero sin garantía de atomicidad:

```json
{
  "resourceType": "Bundle",
  "type": "batch",
  "entry": [
    {
      "resource": {
        "resourceType": "Patient",
        "name": [...]
      },
      "request": {
        "method": "POST",
        "url": "Patient"
      }
    }
  ]
}
```

---

## 🔄 Transacción vs Lote

| Aspecto | Transacción | Lote |
|--------|-----------|------|
| **Atomicidad** | Sí (todo o nada) | No (parcial) |
| **Tipo** | `transaction` | `batch` |
| **Garantía** | Todas las operaciones éxito o todas fallan | Cada operación independiente |
| **Uso** | Operaciones relacionadas | Operaciones independientes |
| **Rendimiento** | Más lento (garantía) | Más rápido |

**Ejemplo de Transacción:**
```
Crear Paciente + Crear Encuentro + Crear Observation
→ Si alguno falla, todos se revierten
```

**Ejemplo de Lote:**
```
Crear 100 Pacientes
→ Si 1 falla, los otros 99 se crean
```

---

## 🔗 Referencias Temporales (urn:uuid:)

Permiten referenciar recursos que se crean en la misma transacción:

```json
{
  "resourceType": "Bundle",
  "type": "transaction",
  "entry": [
    {
      "fullUrl": "urn:uuid:patient-001",
      "resource": {
        "resourceType": "Patient",
        "name": [
          {
            "family": "García",
            "given": ["Juan"]
          }
        ]
      },
      "request": {
        "method": "POST",
        "url": "Patient"
      }
    },
    {
      "fullUrl": "urn:uuid:encounter-001",
      "resource": {
        "resourceType": "Encounter",
        "subject": {
          "reference": "urn:uuid:patient-001"
        },
        "period": {
          "start": "2024-01-31T09:00:00Z"
        }
      },
      "request": {
        "method": "POST",
        "url": "Encounter"
      }
    },
    {
      "fullUrl": "urn:uuid:observation-001",
      "resource": {
        "resourceType": "Observation",
        "subject": {
          "reference": "urn:uuid:patient-001"
        },
        "encounter": {
          "reference": "urn:uuid:encounter-001"
        },
        "code": {
          "coding": [
            {
              "system": "http://loinc.org",
              "code": "8310-5"
            }
          ]
        },
        "valueQuantity": {
          "value": 37.2,
          "unit": "Celsius"
        }
      },
      "request": {
        "method": "POST",
        "url": "Observation"
      }
    }
  ]
}
```

**Respuesta:**
```json
{
  "resourceType": "Bundle",
  "type": "transaction-response",
  "entry": [
    {
      "status": "201 Created",
      "location": "Patient/patient-001/_history/1",
      "etag": "W/\"1\""
    },
    {
      "status": "201 Created",
      "location": "Encounter/encounter-001/_history/1",
      "etag": "W/\"1\""
    },
    {
      "status": "201 Created",
      "location": "Observation/observation-001/_history/1",
      "etag": "W/\"1\""
    }
  ]
}
```

---

## 🔧 Operaciones Condicionales

### Crear si no existe (Conditional Create)

```json
{
  "resourceType": "Bundle",
  "type": "transaction",
  "entry": [
    {
      "resource": {
        "resourceType": "Patient",
        "identifier": [
          {
            "system": "http://hospital.example.com/mrn",
            "value": "MRN123456"
          }
        ],
        "name": [
          {
            "family": "García",
            "given": ["Juan"]
          }
        ]
      },
      "request": {
        "method": "POST",
        "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456"
      }
    }
  ]
}
```

### Actualizar si existe (Conditional Update)

```json
{
  "resourceType": "Bundle",
  "type": "transaction",
  "entry": [
    {
      "resource": {
        "resourceType": "Patient",
        "identifier": [
          {
            "system": "http://hospital.example.com/mrn",
            "value": "MRN123456"
          }
        ],
        "name": [
          {
            "family": "García",
            "given": ["Juan", "Carlos"]
          }
        ]
      },
      "request": {
        "method": "PUT",
        "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456"
      }
    }
  ]
}
```

### Eliminar si existe (Conditional Delete)

```json
{
  "resourceType": "Bundle",
  "type": "transaction",
  "entry": [
    {
      "request": {
        "method": "DELETE",
        "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456"
      }
    }
  ]
}
```

---

## ⚙️ Operaciones Especiales

### $validate - Validar Recurso

Valida un recurso sin guardarlo:

```bash
POST /fhir/Patient/$validate
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "name": [
    {
      "family": "García",
      "given": ["Juan"]
    }
  ],
  "gender": "male"
}
```

**Respuesta exitosa:**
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
      "code": "required",
      "details": {
        "text": "birthDate is required"
      },
      "expression": ["Patient.birthDate"]
    }
  ]
}
```

### $everything - Obtener Todo

Obtiene un recurso y todos los recursos relacionados:

```bash
GET /fhir/Patient/patient-001/$everything
```

**Respuesta:**
```json
{
  "resourceType": "Bundle",
  "type": "searchset",
  "entry": [
    {
      "resource": {
        "resourceType": "Patient",
        "id": "patient-001",
        ...
      }
    },
    {
      "resource": {
        "resourceType": "Encounter",
        "id": "encounter-001",
        "subject": {
          "reference": "Patient/patient-001"
        }
      }
    },
    {
      "resource": {
        "resourceType": "Observation",
        "id": "observation-001",
        "subject": {
          "reference": "Patient/patient-001"
        }
      }
    }
  ]
}
```

### $expand - Expandir ValueSet

Expande un ValueSet para obtener todos los códigos:

```bash
GET /fhir/ValueSet/$expand?url=http://hl7.org/fhir/ValueSet/administrative-gender
```

**Respuesta:**
```json
{
  "resourceType": "ValueSet",
  "expansion": {
    "contains": [
      {
        "system": "http://hl7.org/fhir/administrative-gender",
        "code": "male",
        "display": "Male"
      },
      {
        "system": "http://hl7.org/fhir/administrative-gender",
        "code": "female",
        "display": "Female"
      },
      {
        "system": "http://hl7.org/fhir/administrative-gender",
        "code": "other",
        "display": "Other"
      },
      {
        "system": "http://hl7.org/fhir/administrative-gender",
        "code": "unknown",
        "display": "Unknown"
      }
    ]
  }
}
```

---

## 🐍 Crear Bundle de Transacción en Python

```python
from fhir.resources.bundle import Bundle, BundleEntry, BundleEntryRequest
from fhir.resources.patient import Patient
from fhir.resources.encounter import Encounter
from fhir.resources.observation import Observation
from fhir.resources.humanname import HumanName
from fhir.resources.reference import Reference
from fhir.resources.period import Period
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.quantity import Quantity
import json
import uuid

# Generar UUIDs temporales
patient_uuid = f"urn:uuid:{uuid.uuid4()}"
encounter_uuid = f"urn:uuid:{uuid.uuid4()}"
observation_uuid = f"urn:uuid:{uuid.uuid4()}"

# Crear Paciente
patient = Patient(
    name=[
        HumanName(
            family="García",
            given=["Juan"]
        )
    ],
    gender="male",
    birthDate="1980-05-15"
)

# Crear Encuentro
encounter = Encounter(
    status="finished",
    class_=Coding(
        system="http://terminology.hl7.org/CodeSystem/v3-ActCode",
        code="AMB"
    ),
    subject=Reference(reference=patient_uuid),
    period=Period(
        start="2024-01-31T09:00:00Z",
        end="2024-01-31T09:30:00Z"
    )
)

# Crear Observation
observation = Observation(
    status="final",
    category=[
        CodeableConcept(
            coding=[
                Coding(
                    system="http://terminology.hl7.org/CodeSystem/observation-category",
                    code="vital-signs"
                )
            ]
        )
    ],
    code=CodeableConcept(
        coding=[
            Coding(
                system="http://loinc.org",
                code="8310-5",
                display="Body temperature"
            )
        ]
    ),
    subject=Reference(reference=patient_uuid),
    encounter=Reference(reference=encounter_uuid),
    effectiveDateTime="2024-01-31T09:05:00Z",
    valueQuantity=Quantity(
        value=37.2,
        unit="Celsius",
        system="http://unitsofmeasure.org",
        code="Cel"
    )
)

# Crear Bundle de Transacción
bundle = Bundle(
    type="transaction",
    entry=[
        BundleEntry(
            fullUrl=patient_uuid,
            resource=patient,
            request=BundleEntryRequest(
                method="POST",
                url="Patient"
            )
        ),
        BundleEntry(
            fullUrl=encounter_uuid,
            resource=encounter,
            request=BundleEntryRequest(
                method="POST",
                url="Encounter"
            )
        ),
        BundleEntry(
            fullUrl=observation_uuid,
            resource=observation,
            request=BundleEntryRequest(
                method="POST",
                url="Observation"
            )
        )
    ]
)

# Convertir a JSON
bundle_json = bundle.dict(by_alias=True, exclude_none=True)
print(json.dumps(bundle_json, indent=2))

# Enviar al servidor
import requests

url = "http://fhir-server.example.com/fhir"
headers = {"Content-Type": "application/fhir+json"}

response = requests.post(url, json=bundle_json, headers=headers)
print(f"\nStatus: {response.status_code}")
print(json.dumps(response.json(), indent=2))
```

---

## 🐍 Validar Recurso en Python

```python
import requests
import json
from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName

# Crear paciente incompleto
patient = Patient(
    name=[
        HumanName(
            family="García"
        )
    ]
)

# Convertir a JSON
patient_json = patient.dict(by_alias=True, exclude_none=True)

# Validar en servidor
url = "http://fhir-server.example.com/fhir/Patient/$validate"
headers = {"Content-Type": "application/fhir+json"}

response = requests.post(url, json=patient_json, headers=headers)
outcome = response.json()

print(f"Status: {response.status_code}")
print(f"Valid: {len(outcome.get('issue', [])) == 0}")

for issue in outcome.get('issue', []):
    print(f"- {issue['severity']}: {issue['details']['text']}")
```

---

## 🐍 Obtener Todo con $everything

```python
import requests
import json

url = "http://fhir-server.example.com/fhir/Patient/patient-001/$everything"

response = requests.get(url)
bundle = response.json()

print(f"Total de recursos: {bundle['total']}")

for entry in bundle.get('entry', []):
    resource = entry['resource']
    print(f"- {resource['resourceType']}: {resource['id']}")
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Usar referencias temporales fuera de transacción

**Incorrecto:**
```python
# Crear paciente primero
response = requests.post(url, json=patient_json)
patient_id = response.json()['id']

# Luego crear encuentro con referencia temporal
encounter = Encounter(
    subject=Reference(reference=f"urn:uuid:{patient_id}")  # ❌ Incorrecto
)
```

**Correcto:**
```python
# Usar referencias temporales en transacción
patient_uuid = f"urn:uuid:{uuid.uuid4()}"
encounter = Encounter(
    subject=Reference(reference=patient_uuid)  # ✅ Correcto
)
```

### ❌ Error 2: Mezclar operaciones de lectura y escritura en transacción

**Incorrecto:**
```json
{
  "type": "transaction",
  "entry": [
    {
      "request": {
        "method": "POST",
        "url": "Patient"
      }
    },
    {
      "request": {
        "method": "GET",
        "url": "Patient?name=García"
      }
    }
  ]
}
```

**Correcto:**
```json
{
  "type": "batch",
  "entry": [
    {
      "request": {
        "method": "POST",
        "url": "Patient"
      }
    },
    {
      "request": {
        "method": "GET",
        "url": "Patient?name=García"
      }
    }
  ]
}
```

### ❌ Error 3: No manejar respuestas de transacción

**Incorrecto:**
```python
response = requests.post(url, json=bundle_json)
# Asumir que todo fue exitoso
```

**Correcto:**
```python
response = requests.post(url, json=bundle_json)
bundle_response = response.json()

for i, entry in enumerate(bundle_response.get('entry', [])):
    status = entry.get('status', 'Unknown')
    if not status.startswith('201') and not status.startswith('200'):
        print(f"Error en entrada {i}: {status}")
```

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Explicar los 5 tipos de Bundle
- [ ] Diferenciar entre transacción y lote
- [ ] Usar referencias temporales (urn:uuid:)
- [ ] Crear un Bundle de transacción
- [ ] Implementar operaciones condicionales
- [ ] Usar la operación $validate
- [ ] Usar la operación $everything
- [ ] Manejar respuestas de transacción
- [ ] Crear bundles en Python
- [ ] Enviar bundles a un servidor FHIR

---

## 📝 Resumen de Conocimientos

### Tipos de Bundle

| Tipo | Propósito |
|------|----------|
| `searchset` | Resultado de búsqueda |
| `document` | Documento clínico |
| `message` | Mensaje clínico |
| `transaction` | Múltiples operaciones (atómicas) |
| `batch` | Múltiples operaciones (independientes) |

### Operaciones Especiales

| Operación | Propósito |
|-----------|----------|
| `$validate` | Validar recurso |
| `$everything` | Obtener recurso y relacionados |
| `$expand` | Expandir ValueSet |
| `$lookup` | Buscar código en CodeSystem |

---

## 🔗 Recursos Adicionales

- [FHIR Bundle Resource](https://www.hl7.org/fhir/bundle.html)
- [FHIR Transactions](https://www.hl7.org/fhir/http.html#transaction)
- [FHIR Operations](https://www.hl7.org/fhir/operations.html)

---

## ✅ Verifica tu Comprensión

Antes de continuar, verifica que dominas los conceptos clave de este módulo:

<details>
<summary><strong>Pregunta 1: ¿Cuál es la diferencia principal entre una transacción y un lote?</strong></summary>

**Respuesta:**

Una **transacción** garantiza atomicidad: todas las operaciones se ejecutan o ninguna se ejecuta. Si una operación falla, todas se revierten.

Un **lote** no garantiza atomicidad: cada operación es independiente. Si una falla, las demás continúan ejecutándose.

**Ejemplo:**
- **Transacción:** Crear Paciente + Encuentro + Observation. Si el Encuentro falla, todo se revierte.
- **Lote:** Crear 100 Pacientes. Si 1 falla, los otros 99 se crean igualmente.

</details>

<details>
<summary><strong>Pregunta 2: ¿Qué son las referencias temporales (urn:uuid:) y cuándo se usan?</strong></summary>

**Respuesta:**

Las referencias temporales (`urn:uuid:`) permiten referenciar recursos que se crean en la misma transacción, antes de que reciban un ID permanente del servidor.

**Uso:**
- Se usan **solo dentro de transacciones** para crear relaciones entre recursos nuevos
- El servidor reemplaza automáticamente las referencias temporales con IDs reales en la respuesta

**Ejemplo:**
```json
{
  "fullUrl": "urn:uuid:patient-001",
  "resource": { "resourceType": "Patient", ... },
  "request": { "method": "POST", "url": "Patient" }
},
{
  "resource": {
    "resourceType": "Encounter",
    "subject": { "reference": "urn:uuid:patient-001" }
  },
  "request": { "method": "POST", "url": "Encounter" }
}
```

</details>

<details>
<summary><strong>Pregunta 3: ¿Cuáles son los 5 tipos de Bundle y cuál es el propósito de cada uno?</strong></summary>

**Respuesta:**

| Tipo | Propósito |
|------|----------|
| **searchset** | Resultado de una búsqueda (GET /Patient?name=García) |
| **document** | Documento clínico completo (Composition + recursos relacionados) |
| **message** | Mensaje clínico (MessageHeader + recursos) |
| **transaction** | Múltiples operaciones atómicas (todo o nada) |
| **batch** | Múltiples operaciones independientes (parcial) |

**Diferencia clave:** Los primeros tres son **de respuesta** (el servidor los devuelve), mientras que los últimos dos son **de solicitud** (el cliente los envía).

</details>

<details>
<summary><strong>Pregunta 4: ¿Cómo funcionan las operaciones condicionales en un Bundle?</strong></summary>

**Respuesta:**

Las operaciones condicionales permiten ejecutar acciones basadas en criterios de búsqueda:

- **Conditional Create (POST con query):** Crear si no existe
  ```json
  { "method": "POST", "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456" }
  ```

- **Conditional Update (PUT con query):** Actualizar si existe
  ```json
  { "method": "PUT", "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456" }
  ```

- **Conditional Delete (DELETE con query):** Eliminar si existe
  ```json
  { "method": "DELETE", "url": "Patient?identifier=http://hospital.example.com/mrn|MRN123456" }
  ```

El servidor busca el recurso usando la query y ejecuta la operación si encuentra coincidencias.

</details>

<details>
<summary><strong>Pregunta 5: ¿Cuál es la diferencia entre $validate, $everything y $expand?</strong></summary>

**Respuesta:**

- **$validate:** Valida un recurso sin guardarlo. Devuelve un OperationOutcome con errores/advertencias.
  ```bash
  POST /fhir/Patient/$validate
  ```

- **$everything:** Obtiene un recurso y todos los recursos relacionados (encuentros, observaciones, etc.).
  ```bash
  GET /fhir/Patient/patient-001/$everything
  ```

- **$expand:** Expande un ValueSet para obtener todos los códigos disponibles.
  ```bash
  GET /fhir/ValueSet/$expand?url=http://hl7.org/fhir/ValueSet/administrative-gender
  ```

**Resumen:** $validate = validación, $everything = relaciones, $expand = códigos.

</details>

---

**¡Felicidades! Has completado el Módulo 5 de Bundles, Transacciones y Operaciones.** 🎉

Ahora estás listo para el **Módulo 6: Terminología y Validación**, donde aprenderás a trabajar con sistemas de codificación y validación avanzada.
