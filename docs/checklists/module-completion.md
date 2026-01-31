# Checklist de Completitud de Módulos

Marca cada item cuando lo completes.

---

## Módulo 0: Setup y Preparación

- [ ] Python 3.10+ instalado y verificado
- [ ] Docker Desktop instalado y corriendo
- [ ] Repositorio clonado
- [ ] Branch de training creado (training-session/YYYY-MM-NOMBRE)
- [ ] Virtual environment creado (.venv)
- [ ] Dependencias instaladas (requirements.txt)
- [ ] Archivo .env configurado
- [ ] HAPI FHIR local corriendo (puerto 8080)
- [ ] HAPI FHIR responde a /metadata
- [ ] Primer Patient creado exitosamente
- [ ] Script 00-test-connection.py ejecutado sin errores
- [ ] (Opcional) GCP Healthcare API configurado
- [ ] (Opcional) GCP responde a /metadata

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 1: Interoperabilidad en Salud

- [ ] Leído "Lo mínimo que necesitas saber"
- [ ] Entiendo el problema de interoperabilidad en salud
- [ ] Identifico los 5 actores principales del ecosistema
- [ ] Conozco los estándares relacionados (HL7 v2, DICOM, IHE)
- [ ] Mapeé un flujo clínico básico a recursos FHIR
- [ ] Completado ejercicio de flujo ambulatorio
- [ ] Puedo explicar qué es FHIR y por qué existe
- [ ] Entiendo diferencia entre FHIR e HL7 v2

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 2: FHIR Fundamentos

- [ ] Entiendo estructura de un resource FHIR
- [ ] Conozco diferencia entre id e identifier
- [ ] Creé Patient, Practitioner, Organization
- [ ] Usé references entre recursos
- [ ] Entiendo qué es un profile
- [ ] Conozco qué es un Implementation Guide
- [ ] Script 01-create-patient.py ejecutado
- [ ] Verifiqué recursos en HAPI Web UI

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 3: Recursos y Modelado de Datos

- [ ] Entiendo CodeableConcept vs Coding
- [ ] Usé LOINC para códigos de observación
- [ ] Creé Encounter con participantes
- [ ] Creé Observations linkeadas a Encounter
- [ ] Agregué extension a un resource
- [ ] Entiendo cardinalidad (0..1, 1..1, 0..*, 1..*)
- [ ] Usé UCUM para unidades de medida
- [ ] Script 02-create-encounter-observations.py ejecutado

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 4: REST API y Búsquedas

- [ ] Implementé CRUD completo para Patient
- [ ] Usé search parameters (name, identifier, birthdate)
- [ ] Usé prefijos de comparación (ge, lt, etc.)
- [ ] Implementé paginación con _count
- [ ] Usé _include para traer recursos relacionados
- [ ] Usé _revinclude
- [ ] Ordené resultados con _sort
- [ ] Script 03-search-operations.py ejecutado

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 5: Bundles, Transacciones y Operaciones

- [ ] Creé transaction bundle
- [ ] Usé referencias temporales (urn:uuid:)
- [ ] Implementé conditional create
- [ ] Creé batch bundle
- [ ] Entiendo diferencia transaction vs batch
- [ ] Usé operación $validate
- [ ] Script 04-transaction-bundle.py ejecutado
- [ ] Cargué múltiples recursos en una transacción

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 6: Terminología y Validación

- [ ] Entiendo qué es LOINC y cuándo usarlo
- [ ] Entiendo qué es SNOMED CT y cuándo usarlo
- [ ] Conozco RxNorm para medicamentos
- [ ] Usé $validate para validar recursos
- [ ] Validé contra FHIR base spec
- [ ] (Opcional) Validé contra US Core profile
- [ ] Identifiqué y corregí errores de validación
- [ ] Script 05-validate-resources.py ejecutado

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## Módulo 7: Seguridad y Autenticación

- [ ] Entiendo SMART on FHIR
- [ ] Conozco scopes (patient/*, user/*, system/*)
- [ ] Autentiqué contra GCP Healthcare API con OAuth
- [ ] Implementé manejo de tokens
- [ ] Creé AuditEvent para operación sensible
- [ ] Entiendo flujos EHR Launch vs Standalone
- [ ] (Opcional) Implementé SMART standalone flow
- [ ] Script 06-gcp-auth.py ejecutado

**Tiempo invertido**: ___ horas  
**Fecha completado**: ___________

---

## 🎓 Resumen Total

**Módulos completados**: ___/8

**Tiempo total**: ___ horas

**Fortalezas**:
- 
- 
- 

**Áreas a reforzar**:
- 
- 
- 

**Notas adicionales**:




---

## 📝 Próximos pasos

Una vez completados todos los módulos, proceder a:

- [ ] [Proyecto 1: CLI Tools Suite](../projects/01-cli-tools.md)
- [ ] [Proyecto 2: API REST + Pipeline](../projects/02-api-pipeline.md)
- [ ] [Proyecto 3: Web App Clínica](../projects/03-web-app.md)
