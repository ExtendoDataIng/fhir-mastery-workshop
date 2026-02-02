# 📚 Módulo 6: Terminología y Validación

**⏱️ Duración:** 2 horas  
**📊 Nivel:** Intermedio-Avanzado  
**🎯 Enfoque:** Sistemas de codificación y validación de datos

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender CodeSystems y ValueSets
- ✅ Usar terminologías estándar (LOINC, SNOMED, RxNorm, ICD-10)
- ✅ Implementar binding strength
- ✅ Validar códigos contra ValueSets
- ✅ Usar la operación $validate
- ✅ Interpretar OperationOutcome
- ✅ Crear flujos de validación en Python

---

## 📚 CodeSystems y ValueSets

### CodeSystem

Define un conjunto de códigos:

```json
{
  "resourceType": "CodeSystem",
  "url": "http://example.com/fhir/CodeSystem/patient-status",
  "version": "1.0.0",
  "name": "PatientStatus",
  "title": "Patient Status",
  "status": "active",
  "concept": [
    {
      "code": "active",
      "display": "Active",
      "definition": "Patient is active"
    },
    {
      "code": "inactive",
      "display": "Inactive",
      "definition": "Patient is inactive"
    },
    {
      "code": "deceased",
      "display": "Deceased",
      "definition": "Patient is deceased"
    }
  ]
}
```

### ValueSet

Selecciona códigos de uno o más CodeSystems:

```json
{
  "resourceType": "ValueSet",
  "url": "http://example.com/fhir/ValueSet/patient-status",
  "version": "1.0.0",
  "name": "PatientStatus",
  "title": "Patient Status",
  "status": "active",
  "compose": {
    "include": [
      {
        "system": "http://example.com/fhir/CodeSystem/patient-status",
        "concept": [
          {
            "code": "active",
            "display": "Active"
          },
          {
            "code": "inactive",
            "display": "Inactive"
          }
        ]
      }
    ]
  }
}
```

### Relación CodeSystem ↔ ValueSet

```
CodeSystem (Define códigos)
├─ active
├─ inactive
└─ deceased

ValueSet (Selecciona códigos)
├─ active
└─ inactive
```

---

## 🔗 Binding Strength

Define cuán estrictamente se debe usar un ValueSet:

### Tabla Comparativa de Binding Strengths

| Aspecto | Required | Extensible | Preferred | Example |
|---------|----------|-----------|-----------|---------|
| **Definición** | Código DEBE estar en ValueSet | Código DEBERÍA estar, pero se permiten otros | Código DEBERÍA estar | ValueSet es solo referencia |
| **Validación** | Falla si código no está en VS | Advierte si código no está en VS | Advierte si código no está en VS | No valida |
| **Uso de código externo** | ❌ No permitido | ✅ Permitido (con advertencia) | ✅ Permitido | ✅ Permitido |
| **Severidad de error** | Error | Warning | Information | N/A |
| **Casos de uso** | Campos críticos | Campos extensibles | Campos recomendados | Campos informativos |
| **Ejemplo FHIR** | Patient.gender | Observation.category | Condition.code | Condition.code |

### 1. Required (Requerido)

El código **DEBE** estar en el ValueSet. No se permiten excepciones.

```json
{
  "binding": {
    "strength": "required",
    "valueSet": "http://hl7.org/fhir/ValueSet/administrative-gender"
  }
}
```

**Valores permitidos:**
- male
- female
- other
- unknown

**Ejemplo válido:**
```json
{
  "gender": "male"  // ✅ Válido
}
```

**Ejemplo inválido:**
```json
{
  "gender": "unknown-value"  // ❌ Inválido - no está en ValueSet
}
```

**¿Qué pasa si usas un código fuera del ValueSet?**
- ❌ La validación FALLA
- ❌ El servidor rechaza el recurso
- ❌ OperationOutcome retorna error con severidad "error"
- ❌ El recurso NO se guarda

**Ejemplo de OperationOutcome:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "error",
      "code": "invalid",
      "details": {
        "text": "The code 'unknown-value' is not in the required ValueSet"
      },
      "expression": ["Patient.gender"]
    }
  ]
}
```

**US Core Example - Patient.gender:**
```json
{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "gender": "male"  // ✅ Debe ser: male, female, other, unknown
}
```

### 2. Extensible (Extensible)

El código **DEBERÍA** estar en el ValueSet, pero se permiten otros códigos si es necesario.

```json
{
  "binding": {
    "strength": "extensible",
    "valueSet": "http://hl7.org/fhir/ValueSet/observation-category"
  }
}
```

**Valores recomendados:**
- social-history
- vital-signs
- imaging
- laboratory
- procedure
- survey
- **+ otros códigos permitidos**

**Ejemplo con código en ValueSet:**
```json
{
  "category": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/observation-category",
          "code": "vital-signs"  // ✅ Está en ValueSet
        }
      ]
    }
  ]
}
```

**Ejemplo con código fuera del ValueSet:**
```json
{
  "category": [
    {
      "coding": [
        {
          "system": "http://example.com/custom-categories",
          "code": "custom-observation"  // ✅ Permitido, pero genera advertencia
        }
      ]
    }
  ]
}
```

**¿Qué pasa si usas un código fuera del ValueSet?**
- ✅ La validación PASA
- ✅ El servidor acepta el recurso
- ⚠️ OperationOutcome retorna warning con severidad "warning"
- ✅ El recurso SE GUARDA (pero con advertencia)

**Ejemplo de OperationOutcome:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "warning",
      "code": "invalid",
      "details": {
        "text": "The code 'custom-observation' is not in the extensible ValueSet"
      },
      "expression": ["Observation.category"]
    }
  ]
}
```

**US Core Example - Observation.category:**
```json
{
  "resourceType": "Observation",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-observation-lab"]
  },
  "category": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/observation-category",
          "code": "laboratory"  // ✅ Recomendado, pero otros códigos son permitidos
        }
      ]
    }
  ]
}
```

### 3. Preferred (Preferido)

El código **DEBERÍA** estar en el ValueSet, pero no se valida estrictamente.

```json
{
  "binding": {
    "strength": "preferred",
    "valueSet": "http://hl7.org/fhir/ValueSet/marital-status"
  }
}
```

**Valores recomendados:**
- U (unmarried)
- M (married)
- W (widowed)
- D (divorced)
- L (legally separated)
- S (never married)
- T (domestic partner)
- O (other)

**Ejemplo con código en ValueSet:**
```json
{
  "maritalStatus": {
    "coding": [
      {
        "system": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus",
        "code": "M"  // ✅ Está en ValueSet
      }
    ]
  }
}
```

**Ejemplo con código fuera del ValueSet:**
```json
{
  "maritalStatus": {
    "coding": [
      {
        "system": "http://example.com/custom-marital",
        "code": "in-relationship"  // ✅ Permitido, sin advertencia
      }
    ]
  }
}
```

**¿Qué pasa si usas un código fuera del ValueSet?**
- ✅ La validación PASA
- ✅ El servidor acepta el recurso
- ℹ️ OperationOutcome retorna información con severidad "information"
- ✅ El recurso SE GUARDA (sin advertencia)

**Ejemplo de OperationOutcome:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": [
    {
      "severity": "information",
      "code": "information",
      "details": {
        "text": "The code 'in-relationship' is not in the preferred ValueSet"
      },
      "expression": ["Patient.maritalStatus"]
    }
  ]
}
```

**US Core Example - Patient.maritalStatus:**
```json
{
  "resourceType": "Patient",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]
  },
  "maritalStatus": {
    "coding": [
      {
        "system": "http://terminology.hl7.org/CodeSystem/v3-MaritalStatus",
        "code": "M"  // ✅ Preferido, pero otros códigos son permitidos
      }
    ]
  }
}
```

### 4. Example (Ejemplo)

El ValueSet es solo una referencia o ejemplo. No se valida.

```json
{
  "binding": {
    "strength": "example",
    "valueSet": "http://hl7.org/fhir/ValueSet/condition-code"
  }
}
```

**Valores de ejemplo:**
- Cualquier código SNOMED CT válido
- El ValueSet es solo una guía

**Ejemplo con código en ValueSet:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "59621000",
        "display": "Essential hypertension"  // ✅ Está en ValueSet
      }
    ]
  }
}
```

**Ejemplo con código fuera del ValueSet:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "12345678",
        "display": "Custom condition"  // ✅ Permitido, sin validación
      }
    ]
  }
}
```

**¿Qué pasa si usas un código fuera del ValueSet?**
- ✅ La validación PASA
- ✅ El servidor acepta el recurso
- ✅ No hay advertencias ni información
- ✅ El recurso SE GUARDA (sin comentarios)

**Ejemplo de OperationOutcome:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": []  // Sin problemas
}
```

**US Core Example - Condition.code:**
```json
{
  "resourceType": "Condition",
  "meta": {
    "profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-condition"]
  },
  "code": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "59621000"  // Ejemplo, pero cualquier código SNOMED es válido
      }
    ]
  }
}
```

### Tabla de Decisión: ¿Cuál Binding Strength Usar?

| Pregunta | Respuesta | Binding Strength |
|----------|-----------|------------------|
| ¿Es crítico que el código esté en el ValueSet? | Sí, absolutamente | **Required** |
| ¿Necesitas permitir códigos personalizados en casos especiales? | Sí, pero preferiblemente del ValueSet | **Extensible** |
| ¿Es una recomendación pero no obligatoria? | Sí, es una guía | **Preferred** |
| ¿Es solo un ejemplo o referencia? | Sí, sin validación | **Example** |

**Ejemplos de decisión:**

1. **Patient.gender → Required**
   - Solo 4 valores válidos
   - Crítico para interoperabilidad
   - No hay excepciones

2. **Observation.category → Extensible**
   - Categorías estándar (vital-signs, laboratory, etc.)
   - Pero sistemas pueden tener categorías personalizadas
   - Se permite con advertencia

3. **Patient.maritalStatus → Preferred**
   - Valores estándar recomendados
   - Pero cada país puede tener variaciones
   - Se permite sin advertencia

4. **Condition.code → Example**
   - Cualquier diagnóstico SNOMED CT
   - El ValueSet es solo una referencia
   - Sin validación

---

## 📋 Terminologías Estándar

### LOINC (Logical Observation Identifiers Names and Codes)

**Propósito:** Pruebas de laboratorio y observaciones

**Estructura:**
```
System: http://loinc.org
Code: 2823-3
Display: Hemoglobin [Mass/volume] in Blood
```

**Búsqueda:**
```bash
# Buscar en LOINC
GET /fhir/CodeSystem/loinc?_filter=concept.display=hemoglobin
```

**Códigos Comunes:**

| Concepto | Código | Display |
|----------|--------|---------|
| Hemoglobina | 2823-3 | Hemoglobin [Mass/volume] in Blood |
| Glucosa | 2345-7 | Glucose [Mass/volume] in Serum or Plasma |
| Presión sistólica | 8480-6 | Systolic blood pressure |
| Presión diastólica | 8462-4 | Diastolic blood pressure |
| Temperatura | 8310-5 | Body temperature |
| Frecuencia cardíaca | 8867-4 | Heart rate |
| Frecuencia respiratoria | 9279-1 | Respiratory rate |
| Saturación O2 | 2708-6 | Oxygen saturation in Arterial blood |

### SNOMED CT (Systematized Nomenclature of Medicine)

**Propósito:** Diagnósticos, procedimientos, hallazgos clínicos

**Estructura:**
```
System: http://snomed.info/sct
Code: 59621000
Display: Essential hypertension
```

**Códigos Comunes:**

| Concepto | Código | Display |
|----------|--------|---------|
| Hipertensión esencial | 59621000 | Essential hypertension |
| Diabetes mellitus tipo 2 | 44054006 | Type 2 diabetes mellitus |
| Asma | 195967001 | Asthma |
| Infarto de miocardio | 22298006 | Myocardial infarction |
| Neumonía | 233604007 | Pneumonia |
| Insuficiencia cardíaca | 84514001 | Heart failure |
| Accidente cerebrovascular | 230690007 | Cerebrovascular accident |

### RxNorm (Medicamentos)

**Propósito:** Medicamentos y sustancias

**Estructura:**
```
System: http://www.nlm.nih.gov/research/umls/rxnorm
Code: 52175
Display: Losartan
```

**Códigos Comunes:**

| Medicamento | Código | Display |
|------------|--------|---------|
| Losartán | 52175 | Losartan |
| Metformina | 6809 | Metformin |
| Lisinopril | 30131 | Lisinopril |
| Atorvastatina | 83367 | Atorvastatin |
| Ibuprofeno | 5640 | Ibuprofen |
| Paracetamol | 1191 | Acetaminophen |
| Amoxicilina | 2670 | Amoxicillin |

### ICD-10 (International Classification of Diseases)

**Propósito:** Diagnósticos para facturación y estadísticas

**Estructura:**
```
System: http://hl7.org/fhir/sid/icd-10-cm
Code: I10
Display: Essential (primary) hypertension
```

**Códigos Comunes:**

| Diagnóstico | Código | Display |
|------------|--------|---------|
| Hipertensión esencial | I10 | Essential (primary) hypertension |
| Diabetes tipo 2 | E11 | Type 2 diabetes mellitus |
| Asma | J45 | Asthma |
| Infarto de miocardio | I21 | ST elevation (STEMI) and non-ST elevation (NSTEMI) myocardial infarction |
| Neumonía | J18 | Pneumonia, unspecified organism |

---

## ✅ OperationOutcome

Resultado de una operación (éxito o error):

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
    },
    {
      "severity": "warning",
      "code": "invalid",
      "details": {
        "text": "gender value is not in the required ValueSet"
      },
      "expression": ["Patient.gender"]
    }
  ]
}
```

### Severidades

| Severidad | Significado |
|-----------|-----------|
| `fatal` | Error fatal, operación no se puede completar |
| `error` | Error, operación no se puede completar |
| `warning` | Advertencia, operación se completa pero con problemas |
| `information` | Información, operación se completa exitosamente |

### Códigos de Problema

| Código | Significado |
|--------|-----------|
| `required` | Elemento requerido falta |
| `invalid` | Valor inválido |
| `structure` | Estructura incorrecta |
| `not-found` | Recurso no encontrado |
| `conflict` | Conflicto (ej: versión desactualizada) |
| `processing` | Error de procesamiento |
| `not-supported` | Operación no soportada |

---

## 🔍 Validación con $validate

### Validar Recurso Completo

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
  "gender": "male",
  "birthDate": "1980-05-15"
}
```

**Respuesta exitosa:**
```json
{
  "resourceType": "OperationOutcome",
  "issue": []
}
```

### Validar contra Perfil Específico

```bash
POST /fhir/Patient/$validate
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "meta": {
    "profile": [
      "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"
    ]
  },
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
  ],
  "gender": "male",
  "birthDate": "1980-05-15"
}
```

---

## 🐍 Validación en Python

### Validación Básica

```python
import requests
import json
from fhir.resources.patient import Patient
from fhir.resources.humanname import HumanName

# Crear paciente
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

# Convertir a JSON
patient_json = patient.dict(by_alias=True, exclude_none=True)

# Validar
url = "http://fhir-server.example.com/fhir/Patient/$validate"
headers = {"Content-Type": "application/fhir+json"}

response = requests.post(url, json=patient_json, headers=headers)
outcome = response.json()

# Procesar resultado
if len(outcome.get('issue', [])) == 0:
    print("✅ Paciente válido")
else:
    print("❌ Paciente inválido:")
    for issue in outcome['issue']:
        severity = issue['severity']
        message = issue['details']['text']
        print(f"  [{severity}] {message}")
```

### Validación contra Perfil

```python
import requests
import json
from fhir.resources.patient import Patient
from fhir.resources.meta import Meta
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier

# Crear paciente con perfil
patient = Patient(
    meta=Meta(
        profile=[
            "http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"
        ]
    ),
    identifier=[
        Identifier(
            system="http://hospital.example.com/mrn",
            value="MRN123456"
        )
    ],
    name=[
        HumanName(
            family="García",
            given=["Juan"]
        )
    ],
    gender="male",
    birthDate="1980-05-15"
)

# Validar
patient_json = patient.dict(by_alias=True, exclude_none=True)
url = "http://fhir-server.example.com/fhir/Patient/$validate"
headers = {"Content-Type": "application/fhir+json"}

response = requests.post(url, json=patient_json, headers=headers)
outcome = response.json()

# Procesar resultado
print(f"Válido contra perfil: {len(outcome.get('issue', [])) == 0}")
```

### Validación de Códigos

```python
import requests

# Validar código LOINC
url = "http://fhir-server.example.com/fhir/CodeSystem/loinc/$validate-code"
params = {
    "code": "2823-3",
    "display": "Hemoglobin [Mass/volume] in Blood"
}

response = requests.get(url, params=params)
result = response.json()

if result.get('result'):
    print("✅ Código LOINC válido")
else:
    print("❌ Código LOINC inválido")
    print(result.get('message'))
```

### Validación contra ValueSet

```python
import requests

# Validar código contra ValueSet
url = "http://fhir-server.example.com/fhir/ValueSet/$validate-code"
params = {
    "url": "http://hl7.org/fhir/ValueSet/administrative-gender",
    "code": "male"
}

response = requests.get(url, params=params)
result = response.json()

if result.get('result'):
    print("✅ Código válido en ValueSet")
else:
    print("❌ Código no está en ValueSet")
```

---

## 🔄 Flujo de Validación Completo

```python
import requests
import json
from fhir.resources.observation import Observation
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.quantity import Quantity
from fhir.resources.reference import Reference

def validate_observation(observation_data, fhir_server):
    """
    Valida una Observation contra el servidor FHIR
    """
    
    # Paso 1: Validar estructura básica
    print("1. Validando estructura...")
    try:
        observation = Observation(**observation_data)
        print("   ✅ Estructura válida")
    except Exception as e:
        print(f"   ❌ Error de estructura: {e}")
        return False
    
    # Paso 2: Validar contra servidor
    print("2. Validando contra servidor...")
    url = f"{fhir_server}/Observation/$validate"
    headers = {"Content-Type": "application/fhir+json"}
    
    obs_json = observation.dict(by_alias=True, exclude_none=True)
    response = requests.post(url, json=obs_json, headers=headers)
    outcome = response.json()
    
    if len(outcome.get('issue', [])) == 0:
        print("   ✅ Validación exitosa")
        return True
    else:
        print("   ❌ Errores de validación:")
        for issue in outcome['issue']:
            severity = issue['severity']
            message = issue['details']['text']
            print(f"      [{severity}] {message}")
        return False

# Usar la función
observation_data = {
    "resourceType": "Observation",
    "status": "final",
    "category": [
        {
            "coding": [
                {
                    "system": "http://terminology.hl7.org/CodeSystem/observation-category",
                    "code": "vital-signs"
                }
            ]
        }
    ],
    "code": {
        "coding": [
            {
                "system": "http://loinc.org",
                "code": "8310-5",
                "display": "Body temperature"
            }
        ]
    },
    "subject": {
        "reference": "Patient/patient-001"
    },
    "effectiveDateTime": "2024-01-31T09:05:00Z",
    "valueQuantity": {
        "value": 37.2,
        "unit": "Celsius",
        "system": "http://unitsofmeasure.org",
        "code": "Cel"
    }
}

fhir_server = "http://fhir-server.example.com/fhir"
is_valid = validate_observation(observation_data, fhir_server)
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Usar códigos sin verificar ValueSet

**Incorrecto:**
```python
observation = Observation(
    code=CodeableConcept(
        coding=[
            Coding(
                system="http://loinc.org",
                code="INVALID-CODE"  # ❌ Código no existe
            )
        ]
    )
)
```

**Correcto:**
```python
# Verificar código primero
url = "http://fhir-server.example.com/fhir/CodeSystem/loinc/$validate-code"
params = {"code": "2823-3"}
response = requests.get(url, params=params)

if response.json().get('result'):
    observation = Observation(
        code=CodeableConcept(
            coding=[
                Coding(
                    system="http://loinc.org",
                    code="2823-3"  # ✅ Código válido
                )
            ]
        )
    )
```

### ❌ Error 2: Ignorar OperationOutcome

**Incorrecto:**
```python
response = requests.post(url, json=data)
# Asumir que fue exitoso
```

**Correcto:**
```python
response = requests.post(url, json=data)
outcome = response.json()

if outcome.get('resourceType') == 'OperationOutcome':
    for issue in outcome.get('issue', []):
        if issue['severity'] in ['error', 'fatal']:
            print(f"Error: {issue['details']['text']}")
```

### ❌ Error 3: No usar binding strength correcto

**Incorrecto:**
```json
{
  "gender": "custom-value"  // ❌ No está en ValueSet required
}
```

**Correcto:**
```json
{
  "gender": "male"  // ✅ Está en ValueSet required
}
```

---

## 🧠 Verifica tu Comprensión

Responde las siguientes preguntas para verificar tu comprensión de los conceptos clave:

<details>
<summary><strong>Pregunta 1: Diferencia entre CodeSystem y ValueSet</strong></summary>

**¿Cuál es la diferencia fundamental entre un CodeSystem y un ValueSet?**

A) Un CodeSystem es un conjunto de códigos, mientras que un ValueSet selecciona códigos de uno o más CodeSystems

B) Un ValueSet define códigos, mientras que un CodeSystem los selecciona

C) Son sinónimos, se usan indistintamente

D) Un CodeSystem es para diagnósticos y un ValueSet es para medicamentos

<details>
<summary>Respuesta correcta</summary>

**A) Un CodeSystem es un conjunto de códigos, mientras que un ValueSet selecciona códigos de uno o más CodeSystems**

**Explicación:**
- **CodeSystem**: Define un conjunto completo de códigos (ej: LOINC, SNOMED CT, RxNorm)
- **ValueSet**: Selecciona un subconjunto de códigos de uno o más CodeSystems para un propósito específico

Ejemplo:
- CodeSystem LOINC contiene miles de códigos de laboratorio
- ValueSet "Observation-Category" selecciona solo los códigos relevantes para categorizar observaciones

</details>

</details>

<details>
<summary><strong>Pregunta 2: Binding Strength - Required vs Extensible</strong></summary>

**¿Cuál es la diferencia entre un binding "required" y un binding "extensible"?**

A) Required es más flexible que extensible

B) Required exige que el código esté en el ValueSet, mientras que extensible permite códigos fuera del ValueSet con advertencia

C) Extensible es más restrictivo que required

D) No hay diferencia, son sinónimos

<details>
<summary>Respuesta correcta</summary>

**B) Required exige que el código esté en el ValueSet, mientras que extensible permite códigos fuera del ValueSet con advertencia**

**Explicación:**

| Aspecto | Required | Extensible |
|---------|----------|-----------|
| Código en ValueSet | ✅ Obligatorio | ✅ Recomendado |
| Código fuera de ValueSet | ❌ Rechazado | ⚠️ Advertencia |
| Validación | Falla | Pasa con warning |
| Recurso se guarda | ❌ No | ✅ Sí |

**Ejemplo:**
- `Patient.gender` es **required**: solo male, female, other, unknown
- `Observation.category` es **extensible**: vital-signs, laboratory, etc., pero se permiten otros

</details>

</details>

<details>
<summary><strong>Pregunta 3: Validación y OperationOutcome</strong></summary>

**¿Qué indica un OperationOutcome con severidad "warning" en la validación?**

A) La validación falló completamente

B) El recurso se guardó pero hay problemas que deberías revisar

C) No hay problemas, es solo información

D) El servidor rechazó el recurso

<details>
<summary>Respuesta correcta</summary>

**B) El recurso se guardó pero hay problemas que deberías revisar**

**Explicación:**

Las severidades de OperationOutcome indican:

| Severidad | Significado | Recurso se guarda |
|-----------|-----------|------------------|
| `fatal` | Error fatal | ❌ No |
| `error` | Error | ❌ No |
| `warning` | Advertencia | ✅ Sí |
| `information` | Información | ✅ Sí |

**Ejemplo:**
```json
{
  "severity": "warning",
  "code": "invalid",
  "details": {
    "text": "The code is not in the extensible ValueSet"
  }
}
```

El recurso se guardó, pero deberías revisar por qué usaste un código fuera del ValueSet.

</details>

</details>

<details>
<summary><strong>Pregunta 4: Binding Strength - Preferred vs Example</strong></summary>

**¿Cuál es la diferencia entre un binding "preferred" y un binding "example"?**

A) Preferred es más restrictivo que example

B) Preferred genera advertencias, example no genera ninguna validación

C) Example es más restrictivo que preferred

D) Son exactamente lo mismo

<details>
<summary>Respuesta correcta</summary>

**B) Preferred genera advertencias, example no genera ninguna validación**

**Explicación:**

| Aspecto | Preferred | Example |
|---------|-----------|---------|
| Validación | Información | Sin validación |
| Severidad | information | N/A |
| Recurso se guarda | ✅ Sí | ✅ Sí |
| Propósito | Recomendación | Referencia |

**Ejemplo:**
- `Patient.maritalStatus` es **preferred**: se recomienda usar códigos estándar, pero no se valida
- `Condition.code` es **example**: el ValueSet es solo una referencia, cualquier código SNOMED CT es válido

</details>

</details>

<details>
<summary><strong>Pregunta 5: Validación de Códigos en Python</strong></summary>

**¿Cuál es el propósito de la operación `$validate-code` en FHIR?**

A) Crear nuevos códigos en el servidor

B) Verificar si un código es válido en un CodeSystem o ValueSet específico

C) Eliminar códigos del servidor

D) Traducir códigos entre diferentes CodeSystems

<details>
<summary>Respuesta correcta</summary>

**B) Verificar si un código es válido en un CodeSystem o ValueSet específico**

**Explicación:**

La operación `$validate-code` permite verificar si un código existe y es válido:

```python
# Validar código LOINC
url = "http://fhir-server.example.com/fhir/CodeSystem/loinc/$validate-code"
params = {
    "code": "2823-3",
    "display": "Hemoglobin [Mass/volume] in Blood"
}

response = requests.get(url, params=params)
result = response.json()

if result.get('result'):
    print("✅ Código válido")
else:
    print("❌ Código inválido")
```

**Casos de uso:**
- Validar códigos antes de crear recursos
- Verificar si un código está en un ValueSet específico
- Obtener información sobre un código (display, definición, etc.)

</details>

</details>

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Explicar CodeSystems y ValueSets
- [ ] Entender binding strength
- [ ] Usar LOINC para observaciones
- [ ] Usar SNOMED CT para diagnósticos
- [ ] Usar RxNorm para medicamentos
- [ ] Usar ICD-10 para facturación
- [ ] Interpretar OperationOutcome
- [ ] Validar recursos con $validate
- [ ] Validar códigos contra ValueSets
- [ ] Crear flujos de validación en Python

---

## 📝 Resumen de Conocimientos

### Conceptos Clave

| Concepto | Definición |
|----------|-----------|
| **CodeSystem** | Define un conjunto de códigos |
| **ValueSet** | Selecciona códigos de CodeSystems |
| **Binding** | Restricción de valores permitidos |
| **OperationOutcome** | Resultado de una operación |
| **Validación** | Verificación de conformidad |

### Binding Strength

| Strength | Significado |
|----------|-----------|
| `required` | Código debe estar en ValueSet |
| `extensible` | Código debería estar, pero se permiten otros |
| `preferred` | Código debería estar |
| `example` | ValueSet es solo un ejemplo |

### Terminologías Principales

| Terminología | Propósito | System |
|-------------|----------|--------|
| LOINC | Observaciones | http://loinc.org |
| SNOMED CT | Diagnósticos | http://snomed.info/sct |
| RxNorm | Medicamentos | http://www.nlm.nih.gov/research/umls/rxnorm |
| ICD-10 | Facturación | http://hl7.org/fhir/sid/icd-10-cm |

---

## 🔗 Recursos Adicionales

- [FHIR CodeSystem Resource](https://www.hl7.org/fhir/codesystem.html)
- [FHIR ValueSet Resource](https://www.hl7.org/fhir/valueset.html)
- [FHIR OperationOutcome](https://www.hl7.org/fhir/operationoutcome.html)
- [LOINC Database](https://loinc.org/)
- [SNOMED CT Browser](https://browser.ihtsdotools.org/)

---

**¡Felicidades! Has completado el Módulo 6 de Terminología y Validación.** 🎉

Ahora estás listo para el **Módulo 7: Seguridad y Autenticación**, donde aprenderás a proteger tus implementaciones FHIR.
