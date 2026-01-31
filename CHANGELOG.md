# Changelog

Todos los cambios notables en este curso serán documentados aquí.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

---

## [1.0.0] - 2026-01-31

### 🎉 Lanzamiento Inicial

#### Agregado
- 8 módulos teórico-prácticos completos (M0-M7)
- 3 proyectos express:
  - CLI Tools Suite
  - API REST + Pipeline de ingesta
  - Web App Clínica interactiva
- Setup para HAPI FHIR local con Docker
- Setup para HAPI FHIR en Cloud Run
- Setup para Google Cloud Healthcare API
- Soporte para múltiples instancias FHIR (simular hospital, clínica, lab)
- Scripts Python de ejemplo para cada módulo
- Templates de FHIR resources (Patient, Observation, Encounter, etc.)
- Checklists de progreso
- Referencias rápidas (search parameters, recursos FHIR, errores comunes)
- Script de setup automático
- Documentación completa en español
- Versionado semántico del curso

#### Tecnologías incluidas
- Python 3.10+ con fhir.resources
- HAPI FHIR 6.10.x
- FastAPI para APIs REST
- React + Vite para web app
- Docker y Docker Compose
- Google Cloud Healthcare API
- SMART on FHIR básico

#### Recursos cubiertos
- Patient, Practitioner, Organization
- Encounter, Appointment
- Observation, Condition
- MedicationRequest, Procedure
- ServiceRequest, DiagnosticReport
- Claim, Coverage
- Bundle (transaction, batch, searchset)
- AuditEvent, Provenance

#### Terminologías cubiertas
- LOINC (observaciones, labs)
- SNOMED CT (conceptos clínicos)
- RxNorm (medicamentos)
- UCUM (unidades)
- ICD-10 (diagnósticos)

---

## [Unreleased]

### Planeado para 1.1.0
- [ ] Módulo adicional: FHIR Subscriptions
- [ ] Módulo adicional: CDS Hooks (Clinical Decision Support)
- [ ] Módulo adicional: Bulk Data Export ($export)
- [ ] Proyecto 4: SMART on FHIR app completa
- [ ] Soporte para AWS HealthLake
- [ ] Soporte para Azure Health Data Services
- [ ] Tests automatizados con pytest
- [ ] CI/CD pipeline ejemplo
- [ ] Terraform IaC para despliegues
- [ ] Generación de datos con Synthea
- [ ] Integración con Inferno Testing

### Ideas futuras
- FHIR Mapping Language
- Questionnaire y QuestionnaireResponse
- ImagingStudy y DICOM integration
- GraphQL API sobre FHIR
- Módulo de performance y optimización
- Casos de uso por dominio (oncología, cardiología, etc.)

---

## Cómo leer este changelog

- **Agregado** (Added): Nuevas funcionalidades
- **Cambiado** (Changed): Cambios en funcionalidades existentes
- **Deprecado** (Deprecated): Funcionalidades que se eliminarán pronto
- **Removido** (Removed): Funcionalidades eliminadas
- **Corregido** (Fixed): Bugs corregidos
- **Seguridad** (Security): Vulnerabilidades corregidas
