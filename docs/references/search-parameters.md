# 🔍 Guía Rápida: Parámetros de Búsqueda FHIR

**Referencia rápida para búsquedas en FHIR**

---

## 📋 Tipos de Parámetros

### String
Búsqueda de texto simple

```bash
GET /Patient?name=García
GET /Organization?name:exact=Hospital%20Central
GET /Patient?name:contains=García
```

### Token
Búsqueda de códigos e identificadores

```bash
GET /Patient?identifier=http://hospital.example.com/mrn|MRN123456
GET /Observation?code=2345-7
GET /Patient?gender=male
```

### Reference
Búsqueda por referencias a otros recursos

```bash
GET /Encounter?subject=Patient/patient-001
GET /Observation?subject=Patient/patient-001
GET /ServiceRequest?performer=Practitioner/doc-001
```

### Date
Búsqueda por rango de fechas

```bash
GET /Patient?birthdate=1980-05-15
GET /Patient?birthdate=ge1980-01-01&birthdate=le1990-12-31
GET /Encounter?date=2024-01-31
```

### Quantity
Búsqueda por valores numéricos

```bash
GET /Observation?value-quantity=gt5.4
GET /Observation?value-quantity=lt100
```

---

## 🔤 Prefijos de Búsqueda

| Prefijo | Operador | Ejemplo | Significado |
|---------|----------|---------|-----------|
| (ninguno) | = | `birthdate=1980-05-15` | Igual a |
| `eq` | = | `birthdate=eq1980-05-15` | Igual a |
| `ne` | ≠ | `birthdate=ne1980-05-15` | No igual a |
| `lt` | < | `birthdate=lt1980-05-15` | Menor que |
| `le` | ≤ | `birthdate=le1980-05-15` | Menor o igual |
| `gt` | > | `birthdate=gt1980-05-15` | Mayor que |
| `ge` | ≥ | `birthdate=ge1980-05-15` | Mayor o igual |
| `sa` | >> | `birthdate=sa1980-01-01` | Comienza después |
| `eb` | << | `birthdate=eb1980-12-31` | Termina antes |
| `ap` | ≈ | `value=ap5.4` | Aproximadamente |

---

## 🎯 Modificadores de Búsqueda

| Modificador | Uso | Ejemplo | Resultado |
|------------|-----|---------|-----------|
| `:exact` | Coincidencia exacta | `name:exact=García` | Solo "García" |
| `:contains` | Contiene | `name:contains=García` | "García", "García López" |
| `:missing` | Presente/ausente | `gender:missing=false` | Recursos con género |
| `:type` | Tipo de referencia | `general-practitioner:type=Practitioner` | Solo Practitioners |
| `:not` | Negación | `gender:not=male` | No hombres |
| `:above` | Jerarquía | `code:above=I10` | I10 y códigos padre |
| `:below` | Jerarquía | `code:below=I10` | I10 y códigos hijo |
| `:in` | ValueSet | `code:in=http://valueset.example.com` | Códigos en ValueSet |
| `:not-in` | Fuera ValueSet | `code:not-in=http://valueset.example.com` | Códigos fuera ValueSet |

---

## 🔗 Parámetros Especiales

### _include
Incluir recursos referenciados

```bash
# Incluir médicos generales de pacientes
GET /Patient?_include=Patient:general-practitioner

# Múltiples includes
GET /Encounter?_include=Encounter:subject&_include=Encounter:participant
```

### _revinclude
Incluir recursos que referencian

```bash
# Incluir encuentros de un paciente
GET /Patient?_revinclude=Encounter:subject

# Incluir observaciones de un paciente
GET /Patient?_revinclude=Observation:subject
```

### _sort
Ordenar resultados

```bash
# Ascendente
GET /Patient?_sort=name

# Descendente
GET /Patient?_sort=-birthdate

# Múltiples campos
GET /Patient?_sort=gender,-birthdate
```

### _count
Limitar resultados

```bash
# 10 resultados
GET /Patient?_count=10

# 50 resultados
GET /Patient?_count=50
```

### _offset
Paginación

```bash
# Primeros 10
GET /Patient?_count=10&_offset=0

# Siguientes 10
GET /Patient?_count=10&_offset=10
```

---

## 📊 Búsquedas por Tipo de Recurso

### Patient

| Parámetro | Tipo | Ejemplo |
|-----------|------|---------|
| `name` | string | `?name=García` |
| `given` | string | `?given=Juan` |
| `family` | string | `?family=García` |
| `gender` | token | `?gender=male` |
| `birthdate` | date | `?birthdate=1980-05-15` |
| `identifier` | token | `?identifier=MRN\|123456` |
| `address` | string | `?address=Madrid` |
| `telecom` | token | `?telecom=555-1234` |
| `organization` | reference | `?organization=Organization/org-001` |

### Observation

| Parámetro | Tipo | Ejemplo |
|-----------|------|---------|
| `code` | token | `?code=2345-7` |
| `subject` | reference | `?subject=Patient/patient-001` |
| `encounter` | reference | `?encounter=Encounter/enc-001` |
| `date` | date | `?date=2024-01-31` |
| `status` | token | `?status=final` |
| `value-quantity` | quantity | `?value-quantity=gt95` |
| `component-code` | token | `?component-code=8480-6` |

### Encounter

| Parámetro | Tipo | Ejemplo |
|-----------|------|---------|
| `subject` | reference | `?subject=Patient/patient-001` |
| `date` | date | `?date=2024-01-31` |
| `status` | token | `?status=finished` |
| `type` | token | `?type=185347001` |
| `practitioner` | reference | `?practitioner=Practitioner/doc-001` |
| `service-provider` | reference | `?service-provider=Organization/org-001` |

### Condition

| Parámetro | Tipo | Ejemplo |
|-----------|------|---------|
| `subject` | reference | `?subject=Patient/patient-001` |
| `code` | token | `?code=59621000` |
| `clinical-status` | token | `?clinical-status=active` |
| `encounter` | reference | `?encounter=Encounter/enc-001` |
| `onset-date` | date | `?onset-date=2024-01-31` |

### Medication Request

| Parámetro | Tipo | Ejemplo |
|-----------|------|---------|
| `subject` | reference | `?subject=Patient/patient-001` |
| `medication` | token | `?medication=52175` |
| `status` | token | `?status=active` |
| `intent` | token | `?intent=order` |
| `authoredon` | date | `?authoredon=2024-01-31` |
| `requester` | reference | `?requester=Practitioner/doc-001` |

---

## 💡 Ejemplos Prácticos

### Búsqueda Compleja: Pacientes Hombres Nacidos entre 1980-1990

```bash
GET /Patient?gender=male&birthdate=ge1980-01-01&birthdate=le1990-12-31&_sort=birthdate&_count=20
```

### Búsqueda: Observaciones de Glucosa de un Paciente

```bash
GET /Observation?subject=Patient/patient-001&code=2345-7&_sort=-date&_count=10
```

### Búsqueda: Encuentros con Paciente e Profesional

```bash
GET /Encounter?subject=Patient/patient-001&_include=Encounter:participant&_sort=-date
```

### Búsqueda: Condiciones Activas de un Paciente

```bash
GET /Condition?subject=Patient/patient-001&clinical-status=active
```

### Búsqueda: Medicamentos Activos Ordenados por Fecha

```bash
GET /MedicationRequest?subject=Patient/patient-001&status=active&_sort=-authoredon
```

---

## 🔗 Combinaciones Útiles

### Búsqueda con Paginación

```bash
# Página 1
GET /Patient?_count=10&_offset=0

# Página 2
GET /Patient?_count=10&_offset=10

# Página 3
GET /Patient?_count=10&_offset=20
```

### Búsqueda con Inclusiones

```bash
# Pacientes con sus médicos generales
GET /Patient?_include=Patient:general-practitioner

# Encuentros con pacientes y profesionales
GET /Encounter?_include=Encounter:subject&_include=Encounter:participant

# Observaciones con pacientes y encuentros
GET /Observation?_include=Observation:subject&_include=Observation:encounter
```

### Búsqueda con Ordenamiento

```bash
# Pacientes ordenados por nombre
GET /Patient?_sort=name

# Observaciones ordenadas por fecha descendente
GET /Observation?_sort=-date

# Múltiples criterios
GET /Patient?_sort=gender,-birthdate
```

---

## ⚠️ Errores Comunes

### ❌ Olvidar codificar caracteres especiales

```bash
# Incorrecto
GET /Patient?identifier=http://hospital.example.com/mrn|MRN123456

# Correcto
GET /Patient?identifier=http%3A%2F%2Fhospital.example.com%2Fmrn%7CMRN123456
```

### ❌ Usar parámetros incorrectos

```bash
# Incorrecto
GET /Patient?first-name=Juan

# Correcto
GET /Patient?given=Juan
```

### ❌ Olvidar el tipo de parámetro

```bash
# Incorrecto (token sin sistema)
GET /Patient?identifier=MRN123456

# Correcto
GET /Patient?identifier=http://hospital.example.com/mrn|MRN123456
```

---

## 📚 Recursos Adicionales

- [FHIR Search Specification](https://www.hl7.org/fhir/search.html)
- [Search Parameter Registry](https://www.hl7.org/fhir/searchparameter-registry.html)
- [Patient Search Parameters](https://www.hl7.org/fhir/patient.html#search)
- [Observation Search Parameters](https://www.hl7.org/fhir/observation.html#search)

---

**Última actualización:** 31 de enero de 2024
