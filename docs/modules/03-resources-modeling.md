# 📚 Módulo 3: Recursos y Modelado de Datos

**⏱️ Duración:** 3 horas  
**📊 Nivel:** Intermedio  
**🎯 Enfoque:** Modelado avanzado de datos clínicos con FHIR

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender cardinality y Must Support
- ✅ Trabajar con extensiones FHIR
- ✅ Diferenciar entre CodeableConcept y Coding
- ✅ Usar terminologías estándar (LOINC, SNOMED, UCUM)
- ✅ Crear Encounters con Observations vinculadas
- ✅ Modelar datos clínicos complejos
- ✅ Validar contra perfiles FHIR

---

## 📋 Cardinality y Must Support

### Cardinality

Define el número mínimo y máximo de elementos:

```
Formato: min..max

0..1   = Cero o uno (opcional, máximo uno)
1..1   = Exactamente uno (obligatorio)
0..*   = Cero o más (opcional, múltiples)
1..*   = Uno o más (obligatorio, múltiples)
```

### Ejemplo en Patient

```json
{
  "resourceType": "Patient",
  "id": "patient-001",                    // 1..1 (obligatorio)
  "identifier": [                         // 0..* (opcional, múltiples)
    {
      "system": "...",
      "value": "..."
    }
  ],
  "name": [                               // 1..* (obligatorio, múltiples)
    {
      "family": "García",
      "given": ["Juan"]
    }
  ],
  "gender": "male",                       // 0..1 (opcional)
  "birthDate": "1980-05-15"               // 0..1 (opcional)
}
```

### Must Support

Indica que un elemento **debe ser soportado** por implementaciones conformes:

```
Símbolo: S (en especificaciones)

Patient.identifier (S)      = Debe ser soportado
Patient.name (S)            = Debe ser soportado
Patient.gender (S)          = Debe ser soportado
Patient.birthDate (S)       = Debe ser soportado
```

**Implicaciones Generales:**
- ✅ Debe ser capaz de almacenar el elemento
- ✅ Debe ser capaz de recuperar el elemento
- ✅ Debe ser capaz de procesar el elemento
- ❌ No necesariamente obligatorio (puede estar vacío)

#### Perspectiva del Remitente vs Receptor

Must Support tiene **significados diferentes** según el rol:

**Para el Remitente (Sender):**
- Si el elemento está disponible en el sistema, **DEBE enviarlo**
- Si el elemento no está disponible, puede omitirse
- Responsabilidad: Enviar datos completos cuando existan

**Para el Receptor (Receiver):**
- **DEBE ser capaz de procesar** el elemento cuando se reciba
- **DEBE almacenar** el elemento de forma persistente
- **DEBE recuperar** el elemento en búsquedas posteriores
- Responsabilidad: Implementar soporte completo para el elemento

#### Tabla de Decisión: Si un Elemento es Must Support

| Escenario | Remitente | Receptor | Ejemplo |
|-----------|-----------|----------|---------|
| Elemento disponible en origen | ✅ DEBE enviar | ✅ DEBE procesar | Paciente con género registrado |
| Elemento no disponible | ✅ Puede omitir | ✅ DEBE aceptar ausencia | Paciente sin género conocido |
| Búsqueda por elemento | N/A | ✅ DEBE soportar | Buscar pacientes por gender |
| Validación de perfil | ✅ Cumple si envía | ✅ Cumple si procesa | Validar contra US Core Patient |
| Elemento vacío/nulo | ✅ Puede omitir | ✅ DEBE manejar | Valor null en JSON |

#### Ejemplo: Lectura de Must Support en un Perfil

Cuando lees un perfil FHIR (ej: US Core Patient), verás:

```json
{
  "element": [
    {
      "id": "Patient.identifier",
      "path": "Patient.identifier",
      "mustSupport": true,
      "cardinality": "0..*",
      "definition": "An identifier for this patient"
    },
    {
      "id": "Patient.name",
      "path": "Patient.name",
      "mustSupport": true,
      "cardinality": "1..*",
      "definition": "A name associated with the patient"
    },
    {
      "id": "Patient.birthDate",
      "path": "Patient.birthDate",
      "mustSupport": true,
      "cardinality": "0..1",
      "definition": "The date of birth for the patient"
    }
  ]
}
```

**Interpretación:**
- `mustSupport: true` = Elemento marcado con (S)
- `cardinality: 0..*` = Opcional, pero si existe debe ser soportado
- `cardinality: 1..*` = Obligatorio y debe ser soportado
- Todos estos elementos requieren implementación completa en sistemas conformes

### Tabla de Cardinality en Patient

| Elemento | Cardinality | Must Support | Significado |
|----------|------------|-------------|-----------|
| `id` | 1..1 | - | Obligatorio, asignado por servidor |
| `identifier` | 0..* | S | Opcional, pero si se usa debe ser soportado |
| `name` | 1..* | S | Obligatorio, al menos un nombre |
| `gender` | 0..1 | S | Opcional, pero si se usa debe ser soportado |
| `birthDate` | 0..1 | S | Opcional, pero si se usa debe ser soportado |
| `address` | 0..* | - | Opcional, múltiples direcciones |
| `contact` | 0..* | - | Opcional, contactos de emergencia |

---

## 🔧 Extensiones FHIR

Las extensiones permiten agregar elementos personalizados sin modificar el recurso base.

### Estructura de una Extensión

```json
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
```

**Componentes:**
- `url`: Identificador único de la extensión
- `value[x]`: Valor (puede ser string, CodeableConcept, Quantity, etc.)

### Extensiones Comunes

#### 1. US Core Race

```json
{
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
  ]
}
```

#### 2. US Core Ethnicity

```json
{
  "extension": [
    {
      "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-ethnicity",
      "valueCodeableConcept": {
        "coding": [
          {
            "system": "urn:oid:2.16.840.1.113883.6.238",
            "code": "2135-2",
            "display": "Hispanic or Latino"
          }
        ]
      }
    }
  ]
}
```

#### 3. Patient Birth Sex

```json
{
  "extension": [
    {
      "url": "http://hl7.org/fhir/us/core/StructureDefinition/us-core-birthsex",
      "valueCode": "M"
    }
  ]
}
```

### Crear Extensiones Personalizadas en Python

```python
from fhir.resources.patient import Patient
from fhir.resources.extension import Extension
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding

# Crear extensión personalizada
extension = Extension(
    url="http://hospital.example.com/StructureDefinition/patient-blood-type",
    valueCodeableConcept=CodeableConcept(
        coding=[
            Coding(
                system="http://terminology.hl7.org/CodeSystem/blood-group",
                code="O+",
                display="O positive"
            )
        ]
    )
)

# Agregar a paciente
patient = Patient(
    id="patient-001",
    name=[...],
    extension=[extension]
)
```

---

## 🏥 CodeableConcept vs Coding

### Coding (Código Individual)

```json
{
  "system": "http://snomed.info/sct",
  "code": "59621000",
  "display": "Essential hypertension"
}
```

**Características:**
- Un único código
- Referencia a un sistema de codificación
- Usado cuando hay un código específico

### CodeableConcept (Concepto Codificable)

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

**Características:**
- Múltiples códigos (diferentes sistemas)
- Texto libre adicional
- Usado para conceptos clínicos complejos

### Cuándo Usar Cada Uno

| Situación | Usar |
|-----------|------|
| Un único código de un sistema | `Coding` |
| Múltiples códigos equivalentes | `CodeableConcept` |
| Concepto clínico con múltiples representaciones | `CodeableConcept` |
| Valor de un parámetro de búsqueda | `Coding` |
| Diagnóstico, condición, medicamento | `CodeableConcept` |

---

## 📚 Terminologías Estándar

### LOINC (Logical Observation Identifiers Names and Codes)

**Propósito:** Identificar pruebas de laboratorio y observaciones

**Estructura:**
```
System: http://loinc.org
Code: 2823-3
Display: Hemoglobin [Mass/volume] in Blood
```

**Ejemplos:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3",
        "display": "Hemoglobin [Mass/volume] in Blood"
      }
    ]
  }
}
```

**Códigos Comunes:**
| Concepto | Código LOINC |
|----------|------------|
| Hemoglobina | 2823-3 |
| Glucosa | 2345-7 |
| Presión sistólica | 8480-6 |
| Presión diastólica | 8462-4 |
| Temperatura corporal | 8310-5 |
| Frecuencia cardíaca | 8867-4 |

### SNOMED CT (Systematized Nomenclature of Medicine)

**Propósito:** Codificar diagnósticos, procedimientos, hallazgos clínicos

**Estructura:**
```
System: http://snomed.info/sct
Code: 59621000
Display: Essential hypertension
```

**Ejemplos:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://snomed.info/sct",
        "code": "59621000",
        "display": "Essential hypertension"
      }
    ]
  }
}
```

**Códigos Comunes:**
| Concepto | Código SNOMED |
|----------|------------|
| Hipertensión esencial | 59621000 |
| Diabetes mellitus tipo 2 | 44054006 |
| Asma | 195967001 |
| Infarto de miocardio | 22298006 |
| Neumonía | 233604007 |

### UCUM (Unified Code for Units of Measure)

**Propósito:** Codificar unidades de medida

**Estructura:**
```
System: http://unitsofmeasure.org
Code: g/dL
Display: grams per deciliter
```

**Ejemplos:**
```json
{
  "valueQuantity": {
    "value": 14.5,
    "unit": "g/dL",
    "system": "http://unitsofmeasure.org",
    "code": "g/dL"
  }
}
```

**Unidades Comunes:**
| Unidad | Código UCUM |
|--------|-----------|
| gramos por decilitro | g/dL |
| miligramos por decilitro | mg/dL |
| milímetros de mercurio | mm[Hg] |
| latidos por minuto | /min |
| grados Celsius | Cel |
| grados Fahrenheit | [degF] |

### ICD-10 (International Classification of Diseases)

**Propósito:** Codificar diagnósticos para facturación y estadísticas

**Estructura:**
```
System: http://hl7.org/fhir/sid/icd-10-cm
Code: I10
Display: Essential (primary) hypertension
```

**Ejemplos:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://hl7.org/fhir/sid/icd-10-cm",
        "code": "I10",
        "display": "Essential (primary) hypertension"
      }
    ]
  }
}
```

### RxNorm (Medicamentos)

**Propósito:** Codificar medicamentos

**Estructura:**
```
System: http://www.nlm.nih.gov/research/umls/rxnorm
Code: 52175
Display: Losartan
```

---

## 🏥 Modelar Encounter con Observations

### Estructura Completa

```json
{
  "resourceType": "Encounter",
  "id": "encounter-001",
  "status": "finished",
  "class": {
    "system": "http://terminology.hl7.org/CodeSystem/v3-ActCode",
    "code": "AMB",
    "display": "Ambulatory"
  },
  "type": [
    {
      "coding": [
        {
          "system": "http://snomed.info/sct",
          "code": "185347001",
          "display": "Encounter for problem"
        }
      ]
    }
  ],
  "subject": {
    "reference": "Patient/patient-001"
  },
  "participant": [
    {
      "type": [
        {
          "coding": [
            {
              "system": "http://terminology.hl7.org/CodeSystem/v3-ParticipationType",
              "code": "PPRF",
              "display": "Primary Performer"
            }
          ]
        }
      ],
      "individual": {
        "reference": "Practitioner/doc-001"
      }
    }
  ],
  "period": {
    "start": "2024-01-31T09:00:00Z",
    "end": "2024-01-31T09:30:00Z"
  },
  "reason": [
    {
      "coding": [
        {
          "system": "http://snomed.info/sct",
          "code": "25064002",
          "display": "Headache"
        }
      ]
    }
  ],
  "serviceProvider": {
    "reference": "Organization/clinic-001"
  }
}
```

### Observations Vinculadas

#### Observation 1: Presión Arterial

```json
{
  "resourceType": "Observation",
  "id": "obs-bp-001",
  "status": "final",
  "category": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/observation-category",
          "code": "vital-signs",
          "display": "Vital Signs"
        }
      ]
    }
  ],
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "85354-9",
        "display": "Blood pressure panel with all children optional"
      }
    ]
  },
  "subject": {
    "reference": "Patient/patient-001"
  },
  "encounter": {
    "reference": "Encounter/encounter-001"
  },
  "effectiveDateTime": "2024-01-31T09:05:00Z",
  "component": [
    {
      "code": {
        "coding": [
          {
            "system": "http://loinc.org",
            "code": "8480-6",
            "display": "Systolic blood pressure"
          }
        ]
      },
      "valueQuantity": {
        "value": 140,
        "unit": "mmHg",
        "system": "http://unitsofmeasure.org",
        "code": "mm[Hg]"
      }
    },
    {
      "code": {
        "coding": [
          {
            "system": "http://loinc.org",
            "code": "8462-4",
            "display": "Diastolic blood pressure"
          }
        ]
      },
      "valueQuantity": {
        "value": 90,
        "unit": "mmHg",
        "system": "http://unitsofmeasure.org",
        "code": "mm[Hg]"
      }
    }
  ]
}
```

#### Observation 2: Temperatura

```json
{
  "resourceType": "Observation",
  "id": "obs-temp-001",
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
  "encounter": {
    "reference": "Encounter/encounter-001"
  },
  "effectiveDateTime": "2024-01-31T09:05:00Z",
  "valueQuantity": {
    "value": 37.2,
    "unit": "Celsius",
    "system": "http://unitsofmeasure.org",
    "code": "Cel"
  }
}
```

#### Observation 3: Hemoglobina

```json
{
  "resourceType": "Observation",
  "id": "obs-hgb-001",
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
    "reference": "Patient/patient-001"
  },
  "encounter": {
    "reference": "Encounter/encounter-001"
  },
  "effectiveDateTime": "2024-01-31T10:00:00Z",
  "valueQuantity": {
    "value": 14.5,
    "unit": "g/dL",
    "system": "http://unitsofmeasure.org",
    "code": "g/dL"
  },
  "referenceRange": [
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
  ],
  "interpretation": [
    {
      "coding": [
        {
          "system": "http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation",
          "code": "N",
          "display": "Normal"
        }
      ]
    }
  ]
}
```

---

## 🐍 Crear Encounter con Observations en Python

```python
from fhir.resources.encounter import Encounter
from fhir.resources.observation import Observation
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.reference import Reference
from fhir.resources.period import Period
from fhir.resources.quantity import Quantity
from fhir.resources.observationcomponent import ObservationComponent
from datetime import datetime

# Crear Encounter
encounter = Encounter(
    id="encounter-001",
    status="finished",
    class_=Coding(
        system="http://terminology.hl7.org/CodeSystem/v3-ActCode",
        code="AMB",
        display="Ambulatory"
    ),
    type=[
        CodeableConcept(
            coding=[
                Coding(
                    system="http://snomed.info/sct",
                    code="185347001",
                    display="Encounter for problem"
                )
            ]
        )
    ],
    subject=Reference(reference="Patient/patient-001"),
    period=Period(
        start="2024-01-31T09:00:00Z",
        end="2024-01-31T09:30:00Z"
    ),
    serviceProvider=Reference(reference="Organization/clinic-001")
)

# Crear Observation: Presión Arterial
obs_bp = Observation(
    id="obs-bp-001",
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
                code="85354-9",
                display="Blood pressure panel"
            )
        ]
    ),
    subject=Reference(reference="Patient/patient-001"),
    encounter=Reference(reference="Encounter/encounter-001"),
    effectiveDateTime="2024-01-31T09:05:00Z",
    component=[
        ObservationComponent(
            code=CodeableConcept(
                coding=[
                    Coding(
                        system="http://loinc.org",
                        code="8480-6",
                        display="Systolic blood pressure"
                    )
                ]
            ),
            valueQuantity=Quantity(
                value=140,
                unit="mmHg",
                system="http://unitsofmeasure.org",
                code="mm[Hg]"
            )
        ),
        ObservationComponent(
            code=CodeableConcept(
                coding=[
                    Coding(
                        system="http://loinc.org",
                        code="8462-4",
                        display="Diastolic blood pressure"
                    )
                ]
            ),
            valueQuantity=Quantity(
                value=90,
                unit="mmHg",
                system="http://unitsofmeasure.org",
                code="mm[Hg]"
            )
        )
    ]
)

# Crear Observation: Temperatura
obs_temp = Observation(
    id="obs-temp-001",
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
    subject=Reference(reference="Patient/patient-001"),
    encounter=Reference(reference="Encounter/encounter-001"),
    effectiveDateTime="2024-01-31T09:05:00Z",
    valueQuantity=Quantity(
        value=37.2,
        unit="Celsius",
        system="http://unitsofmeasure.org",
        code="Cel"
    )
)

# Crear Observation: Hemoglobina
obs_hgb = Observation(
    id="obs-hgb-001",
    status="final",
    category=[
        CodeableConcept(
            coding=[
                Coding(
                    system="http://terminology.hl7.org/CodeSystem/observation-category",
                    code="laboratory"
                )
            ]
        )
    ],
    code=CodeableConcept(
        coding=[
            Coding(
                system="http://loinc.org",
                code="2823-3",
                display="Hemoglobin [Mass/volume] in Blood"
            )
        ]
    ),
    subject=Reference(reference="Patient/patient-001"),
    encounter=Reference(reference="Encounter/encounter-001"),
    effectiveDateTime="2024-01-31T10:00:00Z",
    valueQuantity=Quantity(
        value=14.5,
        unit="g/dL",
        system="http://unitsofmeasure.org",
        code="g/dL"
    )
)

# Convertir a JSON
import json

print("=== ENCOUNTER ===")
print(json.dumps(encounter.dict(by_alias=True, exclude_none=True), indent=2))

print("\n=== OBSERVATION: BLOOD PRESSURE ===")
print(json.dumps(obs_bp.dict(by_alias=True, exclude_none=True), indent=2))

print("\n=== OBSERVATION: TEMPERATURE ===")
print(json.dumps(obs_temp.dict(by_alias=True, exclude_none=True), indent=2))

print("\n=== OBSERVATION: HEMOGLOBIN ===")
print(json.dumps(obs_hgb.dict(by_alias=True, exclude_none=True), indent=2))
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Olvidar `system` en Coding

**Incorrecto:**
```json
{
  "code": {
    "coding": [
      {
        "code": "2823-3",
        "display": "Hemoglobin"
      }
    ]
  }
}
```

**Correcto:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3",
        "display": "Hemoglobin [Mass/volume] in Blood"
      }
    ]
  }
}
```

### ❌ Error 2: Usar Coding cuando se necesita CodeableConcept

**Incorrecto:**
```python
observation = Observation(
    code=Coding(
        system="http://loinc.org",
        code="2823-3"
    )
)
```

**Correcto:**
```python
observation = Observation(
    code=CodeableConcept(
        coding=[
            Coding(
                system="http://loinc.org",
                code="2823-3"
            )
        ]
    )
)
```

### ❌ Error 3: No incluir unidades en Quantity

**Incorrecto:**
```json
{
  "valueQuantity": {
    "value": 14.5
  }
}
```

**Correcto:**
```json
{
  "valueQuantity": {
    "value": 14.5,
    "unit": "g/dL",
    "system": "http://unitsofmeasure.org",
    "code": "g/dL"
  }
}
```

### ❌ Error 4: Olvidar vincular Observation a Encounter

**Incorrecto:**
```json
{
  "resourceType": "Observation",
  "subject": {
    "reference": "Patient/patient-001"
  }
}
```

**Correcto:**
```json
{
  "resourceType": "Observation",
  "subject": {
    "reference": "Patient/patient-001"
  },
  "encounter": {
    "reference": "Encounter/encounter-001"
  }
}
```

### ❌ Error 5: Usar códigos incorrectos de LOINC

**Incorrecto:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "HEMOGLOBIN"
      }
    ]
  }
}
```

**Correcto:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3"
      }
    ]
  }
}
```

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Explicar cardinality y Must Support
- [ ] Crear extensiones personalizadas
- [ ] Diferenciar entre Coding y CodeableConcept
- [ ] Usar LOINC para pruebas de laboratorio
- [ ] Usar SNOMED CT para diagnósticos
- [ ] Usar UCUM para unidades de medida
- [ ] Crear un Encounter con múltiples Observations
- [ ] Vincular Observations a un Encounter
- [ ] Validar datos contra terminologías
- [ ] Identificar errores comunes en modelado

---

## 📝 Resumen de Conocimientos

### Conceptos Clave

| Concepto | Definición |
|----------|-----------|
| **Cardinality** | Número mínimo y máximo de elementos |
| **Must Support** | Elemento que debe ser soportado por implementaciones |
| **Extensión** | Elemento personalizado agregado a un recurso |
| **Coding** | Código individual de un sistema |
| **CodeableConcept** | Múltiples códigos equivalentes |
| **Terminología** | Sistema de codificación estándar |
| **Binding** | Restricción de valores permitidos |

### Terminologías Principales

| Terminología | Propósito | System |
|-------------|----------|--------|
| LOINC | Pruebas de laboratorio | http://loinc.org |
| SNOMED CT | Diagnósticos, procedimientos | http://snomed.info/sct |
| UCUM | Unidades de medida | http://unitsofmeasure.org |
| ICD-10 | Diagnósticos para facturación | http://hl7.org/fhir/sid/icd-10-cm |
| RxNorm | Medicamentos | http://www.nlm.nih.gov/research/umls/rxnorm |

---

## 🔗 Recursos Adicionales

- [FHIR Observation Resource](https://www.hl7.org/fhir/observation.html)
- [FHIR Encounter Resource](https://www.hl7.org/fhir/encounter.html)
- [LOINC Database](https://loinc.org/)
- [SNOMED CT Browser](https://browser.ihtsdotools.org/)
- [UCUM Specification](http://unitsofmeasure.org/)

---

## ✅ Verifica tu Comprensión

Responde las siguientes preguntas para evaluar tu dominio de los conceptos del módulo:

<details>
<summary><strong>Pregunta 1: Extensiones Personalizadas</strong></summary>

**¿Cuál es la diferencia principal entre una extensión FHIR y un elemento estándar del recurso?**

A) Las extensiones son más rápidas de procesar  
B) Las extensiones permiten agregar datos personalizados sin modificar el recurso base  
C) Las extensiones solo se usan en sistemas de EHR  
D) Las extensiones no requieren un URL único  

<details>
<summary>Ver respuesta</summary>

**Respuesta correcta: B**

Las extensiones FHIR permiten agregar elementos personalizados a cualquier recurso sin modificar su estructura base. Cada extensión requiere un URL único (`url`) que la identifica y puede contener diferentes tipos de valores (`valueCodeableConcept`, `valueString`, `valueQuantity`, etc.).

**Explicación:**
- A) Incorrecto - La velocidad no es la razón principal
- B) ✅ Correcto - Este es el propósito fundamental de las extensiones
- C) Incorrecto - Las extensiones se usan en cualquier contexto FHIR
- D) Incorrecto - Cada extensión DEBE tener un URL único

</details>

</details>

<details>
<summary><strong>Pregunta 2: CodeableConcept vs Coding</strong></summary>

**¿En cuál de estos casos deberías usar CodeableConcept en lugar de Coding?**

A) Cuando necesitas un único código de un sistema de terminología  
B) Cuando necesitas representar un concepto clínico con múltiples códigos equivalentes  
C) Cuando estás creando un parámetro de búsqueda  
D) Cuando el valor es obligatorio  

<details>
<summary>Ver respuesta</summary>

**Respuesta correcta: B**

`CodeableConcept` se usa cuando necesitas múltiples códigos equivalentes de diferentes sistemas de terminología. Por ejemplo, una hipertensión puede codificarse con SNOMED CT (59621000) e ICD-10 (I10) simultáneamente.

**Explicación:**
- A) Incorrecto - Eso es para `Coding`
- B) ✅ Correcto - `CodeableConcept` permite múltiples códigos
- C) Incorrecto - Los parámetros de búsqueda usan `Coding`
- D) Incorrecto - La obligatoriedad no determina el tipo

**Ejemplo:**
```json
{
  "code": {
    "coding": [
      {"system": "http://snomed.info/sct", "code": "59621000"},
      {"system": "http://hl7.org/fhir/sid/icd-10-cm", "code": "I10"}
    ],
    "text": "Hipertensión esencial"
  }
}
```

</details>

</details>

<details>
<summary><strong>Pregunta 3: Must Support - Perspectiva del Receptor</strong></summary>

**Un sistema receptor recibe un recurso Patient con un elemento marcado como Must Support. ¿Cuál es la responsabilidad del receptor?**

A) Rechazar el recurso si el elemento está vacío  
B) Almacenar el elemento de forma persistente y permitir búsquedas por él  
C) Enviar el elemento en todas las respuestas, incluso si está vacío  
D) Ignorar el elemento si no es obligatorio (cardinality 0..*)  

<details>
<summary>Ver respuesta</summary>

**Respuesta correcta: B**

Para un elemento Must Support, el receptor DEBE:
- ✅ Almacenar el elemento de forma persistente
- ✅ Procesar el elemento cuando se reciba
- ✅ Permitir búsquedas y recuperación del elemento
- ✅ Aceptar la ausencia del elemento (si cardinality es 0..*)

**Explicación:**
- A) Incorrecto - Must Support no significa obligatorio
- B) ✅ Correcto - El receptor debe implementar soporte completo
- C) Incorrecto - Solo envía si está disponible
- D) Incorrecto - Debe soportarlo incluso si es opcional

**Diferencia clave:**
- **Remitente:** Si el dato existe, DEBE enviarlo
- **Receptor:** DEBE ser capaz de procesarlo y almacenarlo

</details>

</details>

<details>
<summary><strong>Pregunta 4: Selección de Terminología Correcta</strong></summary>

**¿Cuál es la terminología correcta para codificar el resultado de una prueba de hemoglobina en una Observation?**

A) SNOMED CT (http://snomed.info/sct)  
B) LOINC (http://loinc.org)  
C) ICD-10 (http://hl7.org/fhir/sid/icd-10-cm)  
D) RxNorm (http://www.nlm.nih.gov/research/umls/rxnorm)  

<details>
<summary>Ver respuesta</summary>

**Respuesta correcta: B**

LOINC es la terminología estándar para identificar pruebas de laboratorio y observaciones. El código LOINC para hemoglobina es **2823-3**.

**Explicación:**
- A) Incorrecto - SNOMED CT se usa para diagnósticos y procedimientos
- B) ✅ Correcto - LOINC es para pruebas de laboratorio
- C) Incorrecto - ICD-10 es para diagnósticos en facturación
- D) Incorrecto - RxNorm es para medicamentos

**Ejemplo correcto:**
```json
{
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "2823-3",
        "display": "Hemoglobin [Mass/volume] in Blood"
      }
    ]
  }
}
```

</details>

</details>

<details>
<summary><strong>Pregunta 5: Cardinality y Must Support Combinados</strong></summary>

**Un elemento tiene cardinality 0..1 y mustSupport true. ¿Cuál es la interpretación correcta?**

A) El elemento es obligatorio y debe enviarse siempre  
B) El elemento es opcional, pero si existe debe ser soportado por el receptor  
C) El elemento puede ignorarse completamente  
D) El elemento debe enviarse solo si el remitente lo considera importante  

<details>
<summary>Ver respuesta</summary>

**Respuesta correcta: B**

Cuando un elemento tiene `cardinality 0..1` y `mustSupport true`:
- **Cardinality 0..1** = Opcional (puede estar presente o ausente)
- **Must Support** = Si está presente, DEBE ser soportado

**Explicación:**
- A) Incorrecto - Cardinality 0..1 significa opcional
- B) ✅ Correcto - Combina opcionalidad con soporte obligatorio
- C) Incorrecto - Debe ser soportado si está presente
- D) Incorrecto - Must Support es un requisito técnico, no una decisión subjetiva

**Implicaciones prácticas:**
- Remitente: Si el dato existe, DEBE enviarlo
- Receptor: DEBE aceptar y procesar el elemento cuando se reciba
- Receptor: DEBE aceptar la ausencia del elemento

**Ejemplo:** `Patient.birthDate` (0..1, S)
- Paciente sin fecha de nacimiento conocida → Receptor acepta ausencia
- Paciente con fecha de nacimiento → Receptor DEBE almacenarla y permitir búsquedas

</details>

</details>

---

**¡Felicidades! Has completado el Módulo 3 de Recursos y Modelado de Datos.** 🎉

Ahora estás listo para el **Módulo 4: REST API y Búsquedas**, donde aprenderás a interactuar con servidores FHIR.
