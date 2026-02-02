# Checklist de Estudio para Certificación HL7 FHIR

## Introducción

Este checklist te ayudará a evaluar tu preparación para el **HL7 FHIR Foundational Implementer Exam**. Úsalo para identificar áreas fuertes y débiles, y priorizar tu estudio.

---

## Cómo Usar Este Checklist

1. **Autoevaluación honesta**: Marca solo lo que realmente dominas
2. **Identifica gaps**: Las áreas sin marcar necesitan más estudio
3. **Prioriza por peso**: Enfócate primero en competencias de mayor peso
4. **Repasa módulos**: Usa las referencias para repasar contenido específico
5. **Practica**: Completa ejercicios y preguntas de práctica

### Criterio de Evaluación

- ✅ **Domino**: Puedo explicarlo claramente y aplicarlo sin consultar
- ⚠️ **Parcial**: Entiendo el concepto pero necesito repasar detalles
- ❌ **Débil**: Necesito estudiar este tema desde cero

---

## Competencia 1: Fundamentos de Interoperabilidad (10-15%)

**Peso en examen**: 6-9 preguntas  
**Módulo de referencia**: [Módulo 1](../modules/01-interoperability.md)

### Conceptos Clave

- [ ] Puedo explicar los 4 niveles de interoperabilidad (técnico, sintáctico, semántico, organizacional)
- [ ] Entiendo la diferencia entre HL7 v2 y FHIR
- [ ] Conozco los principales actores del ecosistema de salud (proveedores, pagadores, pacientes, reguladores)
- [ ] Puedo identificar cuándo usar FHIR vs otros estándares (DICOM, HL7 v2)
- [ ] Entiendo el problema que FHIR resuelve en interoperabilidad

### Preguntas de Autoevaluación

<details>
<summary>¿Puedo explicar por qué la interoperabilidad semántica es más difícil que la sintáctica?</summary>

**Respuesta esperada**: La interoperabilidad sintáctica solo requiere que los sistemas puedan intercambiar datos (mismo formato), pero la semántica requiere que ambos sistemas interpreten los datos de la misma manera. Por ejemplo, dos sistemas pueden intercambiar JSON (sintáctico), pero si uno usa "gender: M" y otro "sex: male", no hay interoperabilidad semántica.

</details>

<details>
<summary>¿Cuándo usaría HL7 v2 en lugar de FHIR?</summary>

**Respuesta esperada**: HL7 v2 sigue siendo apropiado para sistemas legacy que ya lo implementan, para mensajería en tiempo real en hospitales (ADT, ORU), y cuando la infraestructura existente está optimizada para v2. FHIR es mejor para APIs modernas, aplicaciones móviles, e integraciones basadas en web.

</details>

---

## Competencia 2: Conceptos Básicos FHIR (20-25%)

**Peso en examen**: 12-15 preguntas  
**Módulo de referencia**: [Módulo 2](../modules/02-fhir-fundamentals.md)

### Arquitectura FHIR

- [ ] Entiendo la arquitectura de 3 niveles (Resources → Profiles → Implementation Guides)
- [ ] Conozco la estructura básica de un recurso FHIR (resourceType, id, meta, text, extension)
- [ ] Puedo explicar la diferencia entre `id` e `identifier`
- [ ] Entiendo qué es `meta.versionId` y para qué sirve
- [ ] Conozco los elementos narrativos (`text.status`, `text.div`)

### Referencias

- [ ] Puedo crear referencias simples (`reference: "Patient/123"`)
- [ ] Entiendo referencias condicionales
- [ ] Conozco referencias lógicas (identifier-based)
- [ ] Sé cuándo usar `contained` resources

### Cardinalidad

- [ ] Entiendo la notación de cardinalidad (0..1, 1..1, 0..*, 1..*)
- [ ] Puedo identificar elementos obligatorios vs opcionales
- [ ] Entiendo qué significa "Must Support"

### Preguntas de Autoevaluación

<details>
<summary>¿Cuál es la diferencia entre `id` e `identifier` en un recurso?</summary>

**Respuesta esperada**: `id` es el identificador técnico asignado por el servidor FHIR (único en ese servidor), mientras que `identifier` contiene identificadores de negocio externos como número de cédula, MRN del hospital, o número de seguro social. Un recurso tiene un solo `id` pero puede tener múltiples `identifier`.

</details>

<details>
<summary>¿Qué significa cardinality 1..*?</summary>

**Respuesta esperada**: Significa que el elemento es obligatorio (1) y puede repetirse múltiples veces (*). Por ejemplo, `Patient.name` tiene cardinality 0..* (opcional, puede repetirse), mientras que `Observation.code` tiene 1..1 (obligatorio, solo uno).

</details>

---

## Competencia 3: Recursos y Tipos de Datos (20-25%)

**Peso en examen**: 12-15 preguntas  
**Módulo de referencia**: [Módulo 3](../modules/03-resources-modeling.md)

### Recursos Básicos

- [ ] Conozco la estructura de Patient (name, gender, birthDate, identifier)
- [ ] Conozco la estructura de Observation (code, value, subject, effectiveDateTime)
- [ ] Conozco la estructura de Condition (code, subject, clinicalStatus, verificationStatus)
- [ ] Conozco la estructura de Encounter (status, class, subject, period)
- [ ] Conozco la estructura de Practitioner (name, identifier, qualification)

### Tipos de Datos Complejos

- [ ] Entiendo CodeableConcept vs Coding
- [ ] Puedo usar Quantity correctamente (value, unit, system, code)
- [ ] Entiendo Period (start, end)
- [ ] Conozco Range (low, high)
- [ ] Entiendo HumanName (family, given, prefix, suffix)

### Extensiones

- [ ] Sé cuándo usar extensiones
- [ ] Entiendo la estructura de una extensión (url, value[x])
- [ ] Conozco extensiones comunes de US Core (race, ethnicity, birthsex)

### Terminologías

- [ ] Conozco LOINC y cuándo usarlo (códigos de laboratorio)
- [ ] Conozco SNOMED CT y cuándo usarlo (diagnósticos, procedimientos)
- [ ] Conozco UCUM para unidades de medida
- [ ] Conozco ICD-10 para facturación
- [ ] Conozco RxNorm para medicamentos

### Preguntas de Autoevaluación

<details>
<summary>¿Cuál es la diferencia entre CodeableConcept y Coding?</summary>

**Respuesta esperada**: `Coding` representa un código único de un sistema específico (ej: LOINC 85354-9). `CodeableConcept` puede contener múltiples `Coding` del mismo concepto en diferentes sistemas, más un texto libre. Por ejemplo, un diagnóstico puede tener códigos en SNOMED CT, ICD-10, y texto en español.

</details>

<details>
<summary>¿Cuándo usaría una extensión en lugar de un elemento estándar?</summary>

**Respuesta esperada**: Usa extensiones cuando necesitas capturar datos que no están en el recurso base de FHIR. Por ejemplo, US Core define extensiones para raza y etnicidad porque no están en Patient base. Solo usa extensiones cuando no existe un elemento estándar que sirva.

</details>

---

## Competencia 4: REST API y Búsquedas (15-20%)

**Peso en examen**: 9-12 preguntas  
**Módulo de referencia**: [Módulo 4](../modules/04-rest-api-search.md)

### Operaciones CRUD

- [ ] Conozco los métodos HTTP para CRUD (POST, GET, PUT, DELETE)
- [ ] Entiendo los códigos de estado HTTP (200, 201, 204, 400, 404, 422, 500)
- [ ] Sé cómo crear un recurso (POST [base]/[type])
- [ ] Sé cómo leer un recurso (GET [base]/[type]/[id])
- [ ] Sé cómo actualizar un recurso (PUT [base]/[type]/[id])
- [ ] Sé cómo eliminar un recurso (DELETE [base]/[type]/[id])

### Búsquedas

- [ ] Puedo construir búsquedas simples (name, gender, birthdate)
- [ ] Entiendo los prefijos de búsqueda (eq, ne, lt, le, gt, ge, sa, eb, ap)
- [ ] Conozco los modificadores de búsqueda (:exact, :contains, :missing)
- [ ] Puedo usar búsquedas encadenadas (Observation?subject.name=García)
- [ ] Entiendo reverse chaining (_has:)

### _include y _revinclude

- [ ] Sé cuándo usar _include para incluir recursos referenciados
- [ ] Sé cuándo usar _revinclude para incluir recursos que referencian
- [ ] Entiendo la diferencia entre _include y búsquedas encadenadas

### Paginación

- [ ] Entiendo cómo funciona la paginación con _count
- [ ] Puedo navegar páginas usando los links del Bundle
- [ ] Conozco _sort para ordenar resultados

### Preguntas de Autoevaluación

<details>
<summary>¿Cuál es la diferencia entre _include y búsquedas encadenadas?</summary>

**Respuesta esperada**: Búsquedas encadenadas filtran recursos basándose en propiedades de recursos relacionados (ej: `Observation?subject.name=García` busca Observations cuyo paciente se llama García). `_include` no filtra, solo incluye recursos relacionados en el resultado (ej: `Observation?code=85354-9&_include=Observation:subject` busca Observations y además incluye los Patients referenciados).

</details>

<details>
<summary>¿Qué significa el prefijo de búsqueda "ap" (approximately)?</summary>

**Respuesta esperada**: "ap" busca valores aproximados, útil para fechas y cantidades. Por ejemplo, `birthdate=ap2000-01-01` podría encontrar pacientes nacidos cerca de esa fecha (con un margen de tolerancia definido por el servidor).

</details>

---

## Competencia 5: Bundles y Transacciones (10-15%)

**Peso en examen**: 6-9 preguntas  
**Módulo de referencia**: [Módulo 5](../modules/05-bundles-transactions.md)

### Tipos de Bundle

- [ ] Conozco los 5 tipos de Bundle (searchset, document, message, transaction, batch)
- [ ] Sé cuándo usar transaction vs batch
- [ ] Entiendo la diferencia entre atomicidad de transaction vs batch

### Referencias Temporales

- [ ] Puedo usar referencias temporales (urn:uuid:) en transacciones
- [ ] Entiendo cómo se resuelven las referencias después de la transacción

### Operaciones Condicionales

- [ ] Conozco conditional create (ifNoneExist)
- [ ] Conozco conditional update (ifMatch)
- [ ] Conozco conditional delete

### Operaciones Especiales

- [ ] Entiendo $validate para validar recursos
- [ ] Entiendo $everything para obtener todo sobre un paciente
- [ ] Entiendo $expand para expandir ValueSets

### Preguntas de Autoevaluación

<details>
<summary>¿Cuál es la diferencia entre transaction y batch Bundle?</summary>

**Respuesta esperada**: Transaction es atómico: o todas las operaciones tienen éxito o todas fallan (rollback). Batch procesa cada operación independientemente: algunas pueden tener éxito y otras fallar. Usa transaction cuando las operaciones están relacionadas y deben ser consistentes.

</details>

<details>
<summary>¿Para qué sirven las referencias temporales (urn:uuid:)?</summary>

**Respuesta esperada**: Permiten referenciar recursos que aún no existen en el servidor dentro de una transacción. Por ejemplo, puedes crear un Patient y un Observation que lo referencia en la misma transacción usando `urn:uuid:patient-temp-id`. El servidor reemplaza estas referencias con IDs reales después de crear los recursos.

</details>

---

## Competencia 6: Conformance e Implementation Guides (10-15%)

**Peso en examen**: 6-9 preguntas  
**Módulo de referencia**: [Módulo 8](./08-conformance-ig.md)

### CapabilityStatement

- [ ] Entiendo qué es un CapabilityStatement
- [ ] Puedo leer las interactions soportadas (read, search, create, update, delete)
- [ ] Puedo identificar los searchParams soportados
- [ ] Entiendo los modos (server, client)

### StructureDefinition

- [ ] Puedo leer un perfil (StructureDefinition)
- [ ] Entiendo constraints (cardinality, Must Support, fixed values)
- [ ] Puedo identificar extensiones definidas en un perfil
- [ ] Entiendo slicing

### Implementation Guides

- [ ] Conozco US Core y su propósito
- [ ] Conozco IPA (International Patient Access)
- [ ] Puedo navegar un IG para encontrar perfiles
- [ ] Entiendo cómo validar contra un perfil

### Binding Strength

- [ ] Entiendo required binding (solo códigos del ValueSet)
- [ ] Entiendo extensible binding (preferir ValueSet, pero otros permitidos)
- [ ] Entiendo preferred binding (sugerido pero no obligatorio)
- [ ] Entiendo example binding (solo ejemplo)

### Preguntas de Autoevaluación

<details>
<summary>¿Qué es un CapabilityStatement y para qué sirve?</summary>

**Respuesta esperada**: Es un recurso que describe las capacidades de un servidor FHIR: qué recursos soporta, qué operaciones permite (read, search, create, etc.), qué parámetros de búsqueda acepta, y qué perfiles implementa. Los clientes pueden consultar el CapabilityStatement para saber cómo interactuar con el servidor.

</details>

<details>
<summary>¿Cuál es la diferencia entre required y extensible binding?</summary>

**Respuesta esperada**: Required binding significa que SOLO puedes usar códigos del ValueSet especificado (validación falla si usas otros). Extensible binding significa que debes preferir códigos del ValueSet, pero si no existe un código apropiado, puedes usar uno de otro sistema (validación pasa con warning).

</details>

---

## Plan de Estudio Sugerido (8-12 horas)

### Fase 1: Evaluación Inicial (1 hora)

- [ ] Completar este checklist honestamente
- [ ] Identificar las 3 áreas más débiles
- [ ] Priorizar por peso en examen

### Fase 2: Estudio Enfocado (4-6 horas)

**Prioridad Alta** (estudiar primero):
- [ ] Competencia 2: Conceptos básicos FHIR (20-25%)
- [ ] Competencia 3: Recursos y tipos de datos (20-25%)
- [ ] Competencia 4: REST API (15-20%)

**Prioridad Media**:
- [ ] Competencia 6: Conformance e IGs (10-15%)
- [ ] Competencia 5: Bundles (10-15%)

**Prioridad Baja**:
- [ ] Competencia 1: Interoperabilidad (10-15%)

### Fase 3: Práctica (3-4 horas)

- [ ] Completar banco de 75 preguntas de práctica
- [ ] Revisar respuestas incorrectas en profundidad
- [ ] Repasar temas donde cometiste errores

### Fase 4: Simulacro (1.5 horas)

- [ ] Realizar examen de práctica cronometrado (90 minutos)
- [ ] Evaluar resultado (objetivo: >70%)
- [ ] Identificar últimas áreas a reforzar

### Fase 5: Repaso Final (1 hora)

- [ ] Revisar conceptos clave de áreas débiles
- [ ] Repasar terminologías (LOINC, SNOMED, UCUM)
- [ ] Revisar códigos de estado HTTP
- [ ] Descansar bien antes del examen

---

## Recursos de Repaso por Competencia

| Competencia | Módulo | Ejercicios | Tiempo Estimado |
|-------------|--------|------------|-----------------|
| Interoperabilidad | [Módulo 1](../modules/01-interoperability.md) | Mapeo de recursos | 1.5h |
| Conceptos FHIR | [Módulo 2](../modules/02-fhir-fundamentals.md) | Crear recursos básicos | 2h |
| Recursos | [Módulo 3](../modules/03-resources-modeling.md) | Modelar escenarios clínicos | 2.5h |
| REST API | [Módulo 4](../modules/04-rest-api-search.md) | Búsquedas avanzadas | 2h |
| Bundles | [Módulo 5](../modules/05-bundles-transactions.md) | Transacciones | 2h |
| Conformance | [Módulo 8](./08-conformance-ig.md) | Validar contra US Core | 2h |

---

## Indicadores de Preparación

### Estás listo si:

- ✅ Marcaste >80% de los items en este checklist
- ✅ Obtuviste >70% en el examen de práctica
- ✅ Puedes explicar conceptos sin consultar documentación
- ✅ Completaste todos los ejercicios prácticos del workshop
- ✅ Puedes navegar la especificación FHIR con confianza

### Necesitas más estudio si:

- ❌ Marcaste <60% de los items
- ❌ Obtuviste <60% en el examen de práctica
- ❌ Tienes dudas sobre conceptos fundamentales
- ❌ No puedes construir búsquedas sin consultar
- ❌ No entiendes la diferencia entre tipos de datos

---

## Mensaje Final

Este checklist es una herramienta de autoevaluación. Sé honesto contigo mismo: marcar todo sin realmente dominar los conceptos solo te perjudicará en el examen.

**Recuerda**: El objetivo no es solo aprobar el examen, sino dominar FHIR para aplicarlo en tu trabajo.

¡Éxito en tu preparación! 📚
