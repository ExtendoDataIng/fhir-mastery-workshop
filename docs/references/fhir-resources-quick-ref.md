# FHIR Resources - Referencia Rápida

Recursos FHIR más comunes usados en el curso.

---

## 🧑 Administrativos

### Patient

**Propósito**: Demografía de pacientes

**Elementos clave**:
- `identifier`: IDs de negocio (cédula, pasaporte, historia clínica)
- `name`: Nombre(s) del paciente
- `gender`: male, female, other, unknown
- `birthDate`: Fecha de nacimiento
- `address`: Dirección(es)
- `telecom`: Teléfono, email

**Búsquedas comunes**:
```
GET /Patient?name=Garcia
GET /Patient?identifier=12345
GET /Patient?birthdate=ge1990-01-01
GET /Patient?gender=female&address-city=SanJose
```

**Casos de uso**: Registro de pacientes, identificación única, demografía

---

### Practitioner

**Propósito**: Profesionales de salud (médicos, enfermeras, etc.)

**Elementos clave**:
- `identifier`: ID profesional (licencia médica)
- `name`: Nombre del profesional
- `telecom`: Contacto
- `qualification`: Especialidades, certificaciones

**Búsquedas comunes**:
```
GET /Practitioner?name=Dr.Rodriguez
GET /Practitioner?identifier=MED-12345
```

**Casos de uso**: Directorio médico, asignación de responsabilidades

---

### Organization

**Propósito**: Instituciones (hospitales, clínicas, labs)

**Elementos clave**:
- `identifier`: ID de institución (RUC, NPI)
- `name`: Nombre de organización
- `type`: Tipo (hospital, lab, pharmacy)
- `address`: Ubicación
- `telecom`: Contacto

**Búsquedas comunes**:
```
GET /Organization?name=Hospital
GET /Organization?type=hospital
GET /Organization?address-city=Heredia
```

**Casos de uso**: Directorio de instituciones, red de proveedores

---

## 🏥 Atención Clínica

### Encounter

**Propósito**: Interacción clínica (consulta, hospitalización, emergencia)

**Elementos clave**:
- `status`: planned, in-progress, finished, cancelled
- `class`: ambulatory, emergency, inpatient
- `type`: Tipo de encuentro (consulta general, control, etc.)
- `subject`: Referencia a Patient
- `participant`: Practitioner(s) involucrados
- `period`: Inicio y fin
- `reasonCode`: Motivo de consulta
- `hospitalization`: Info de hospitalización

**Búsquedas comunes**:
```
GET /Encounter?subject=Patient/123
GET /Encounter?date=ge2026-01-01
GET /Encounter?class=AMB
GET /Encounter?status=in-progress
```

**Casos de uso**: Historial de atención, facturación, reportes

---

### Observation

**Propósito**: Mediciones, resultados de labs, signos vitales

**Elementos clave**:
- `status`: registered, preliminary, final, amended
- `category`: vital-signs, laboratory, imaging, etc.
- `code`: LOINC code (qué se midió)
- `subject`: Patient
- `encounter`: Encounter relacionado
- `effectiveDateTime`: Cuándo se tomó medición
- `valueQuantity`: Valor numérico + unidad
- `valueCodeableConcept`: Valor codificado
- `interpretation`: normal, high, low
- `referenceRange`: Rango normal

**Búsquedas comunes**:
```
GET /Observation?subject=Patient/123
GET /Observation?code=8480-6
GET /Observation?date=ge2026-01-01&date=le2026-01-31
GET /Observation?category=vital-signs
GET /Observation?code-value-quantity=8480-6$gt140
```

**Casos de uso**: Signos vitales, resultados de laboratorio, gráficas

**LOINC codes comunes**:
- `8480-6`: Presión arterial sistólica
- `8462-4`: Presión arterial diastólica
- `29463-7`: Peso corporal
- `8302-2`: Altura
- `39156-5`: IMC (BMI)
- `2339-0`: Glucosa
- `718-7`: Hemoglobina

---

### Condition

**Propósito**: Diagnósticos, problemas, síntomas

**Elementos clave**:
- `clinicalStatus`: active, inactive, resolved
- `verificationStatus`: confirmed, provisional, differential
- `category`: problem-list-item, encounter-diagnosis
- `severity`: mild, moderate, severe
- `code`: SNOMED CT code
- `subject`: Patient
- `encounter`: Encounter donde se diagnosticó
- `onsetDateTime`: Cuándo comenzó

**Búsquedas comunes**:
```
GET /Condition?subject=Patient/123
GET /Condition?clinical-status=active
GET /Condition?code=http://snomed.info/sct|73211009
```

**Casos de uso**: Lista de problemas, historial médico

---

### Procedure

**Propósito**: Procedimientos realizados (cirugías, terapias, etc.)

**Elementos clave**:
- `status`: preparation, in-progress, completed
- `code`: CPT/SNOMED code
- `subject`: Patient
- `encounter`: Encounter
- `performedDateTime`: Cuándo se realizó
- `performer`: Quién lo realizó

**Búsquedas comunes**:
```
GET /Procedure?subject=Patient/123
GET /Procedure?date=ge2026-01-01
GET /Procedure?code=http://snomed.info/sct|80146002
```

**Casos de uso**: Historial quirúrgico, facturación

---

## 💊 Medicamentos

### MedicationRequest

**Propósito**: Prescripciones de medicamentos

**Elementos clave**:
- `status`: active, completed, stopped
- `intent`: order, plan, proposal
- `medicationCodeableConcept`: RxNorm code
- `subject`: Patient
- `encounter`: Encounter
- `authoredOn`: Fecha de prescripción
- `requester`: Practitioner que prescribe
- `dosageInstruction`: Dosis, frecuencia, ruta

**Búsquedas comunes**:
```
GET /MedicationRequest?subject=Patient/123
GET /MedicationRequest?status=active
GET /MedicationRequest?authoredon=ge2026-01-01
```

**Casos de uso**: Recetas, historial de medicamentos, interacciones

---

## 📅 Citas

### Appointment

**Propósito**: Citas programadas

**Elementos clave**:
- `status`: proposed, pending, booked, fulfilled, cancelled
- `serviceType`: Tipo de servicio
- `specialty`: Especialidad requerida
- `appointmentType`: Rutina, emergencia, follow-up
- `start`, `end`: Fecha/hora
- `participant`: Patient, Practitioner, Location

**Búsquedas comunes**:
```
GET /Appointment?patient=Patient/123
GET /Appointment?date=ge2026-02-01&date=le2026-02-28
GET /Appointment?status=booked
GET /Appointment?practitioner=Practitioner/456
```

**Casos de uso**: Sistema de citas, recordatorios

---

## 🧪 Laboratorio

### ServiceRequest

**Propósito**: Órdenes de servicios (labs, imágenes, etc.)

**Elementos clave**:
- `status`: draft, active, completed
- `intent`: order, plan
- `code`: LOINC code de lo que se ordena
- `subject`: Patient
- `encounter`: Encounter
- `authoredOn`: Cuándo se ordenó
- `requester`: Quién ordenó

**Búsquedas comunes**:
```
GET /ServiceRequest?subject=Patient/123
GET /ServiceRequest?status=active
GET /ServiceRequest?code=http://loinc.org|24331-1
```

**Casos de uso**: Órdenes de laboratorio, tracking de estudios

---

### DiagnosticReport

**Propósito**: Resultados de estudios diagnósticos

**Elementos clave**:
- `status`: registered, partial, final
- `category`: LAB, RAD, etc.
- `code`: Tipo de reporte
- `subject`: Patient
- `encounter`: Encounter
- `effectiveDateTime`: Cuándo se realizó
- `issued`: Cuándo se emitió el reporte
- `result`: Referencias a Observation(s)

**Búsquedas comunes**:
```
GET /DiagnosticReport?subject=Patient/123
GET /DiagnosticReport?date=ge2026-01-01
GET /DiagnosticReport?category=LAB
```

**Casos de uso**: Reportes de laboratorio, resultados de imágenes

---

## 💰 Facturación

### Claim

**Propósito**: Reclamos de seguro

**Elementos clave**:
- `status`: active, cancelled, entered-in-error
- `type`: institutional, professional, pharmacy
- `use`: claim, preauthorization
- `patient`: Patient
- `provider`: Organization/Practitioner
- `insurance`: Cobertura aplicada
- `item`: Servicios/procedimientos reclamados

**Búsquedas comunes**:
```
GET /Claim?patient=Patient/123
GET /Claim?status=active
GET /Claim?use=claim
```

**Casos de uso**: Facturación a aseguradoras, reembolsos

---

## 📦 Bundles

### Bundle

**Propósito**: Colección de recursos

**Tipos**:
- `document`: Documento clínico inmutable
- `message`: Mensaje entre sistemas
- `transaction`: Transacción atómica
- `batch`: Batch de operaciones independientes
- `searchset`: Resultado de búsqueda
- `collection`: Colección arbitraria

**Elementos clave**:
- `type`: Tipo de bundle
- `entry`: Array de recursos
- `entry.request`: Para transaction/batch (method, url)
- `entry.response`: Respuesta del servidor

**Casos de uso**:
- **transaction**: Crear múltiples recursos atómicamente
- **batch**: Carga masiva de datos
- **searchset**: Retorno de búsquedas

---

## 🔒 Seguridad y Auditoría

### AuditEvent

**Propósito**: Registro de accesos y operaciones

**Elementos clave**:
- `type`: Tipo de evento (access, creation, etc.)
- `action`: C (create), R (read), U (update), D (delete)
- `recorded`: Timestamp
- `agent`: Quién realizó acción
- `source`: Sistema origen
- `entity`: Qué recurso fue afectado

**Casos de uso**: Auditoría HIPAA, troubleshooting, compliance

---

## 📊 Resumen por Caso de Uso

### Consulta Ambulatoria
1. **Patient**: Demografía
2. **Appointment**: Cita programada
3. **Encounter**: Registro de consulta
4. **Observation**: Signos vitales
5. **Condition**: Diagnóstico
6. **MedicationRequest**: Prescripción

### Laboratorio Clínico
1. **Patient**: Paciente
2. **ServiceRequest**: Orden de examen
3. **Specimen**: Muestra (sangre, orina)
4. **Observation**: Resultados individuales
5. **DiagnosticReport**: Reporte consolidado

### Facturación
1. **Patient**: Paciente
2. **Coverage**: Seguro
3. **Encounter**: Encuentro facturado
4. **Claim**: Reclamo
5. **ClaimResponse**: Respuesta de aseguradora

---

## 🔗 Referencias

- [FHIR R4 Resource Index](http://hl7.org/fhir/R4/resourcelist.html)
- [US Core Profiles](http://hl7.org/fhir/us/core/)
- [LOINC Database](https://loinc.org/)
- [SNOMED CT Browser](https://browser.ihtsdotools.org/)
- [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)
