# Banco de Preguntas de Práctica - Certificación HL7 FHIR

## Introducción

Este banco contiene **75 preguntas** tipo examen para prepararte para el **HL7 FHIR Foundational Implementer Exam**. Las preguntas están organizadas por competencia y reflejan el estilo y dificultad del examen real.

### Instrucciones

- Cada pregunta tiene 4 opciones (A, B, C, D)
- Solo una respuesta es correcta
- Tiempo sugerido: 90 segundos por pregunta
- Usa las explicaciones para aprender de tus errores

### Distribución por Competencia

| Competencia | Preguntas | Peso en Examen |
|-------------|-----------|----------------|
| Interoperabilidad | 10 | 10-15% |
| Conceptos básicos FHIR | 18 | 20-25% |
| Recursos y tipos de datos | 18 | 20-25% |
| REST API y búsquedas | 15 | 15-20% |
| Bundles y transacciones | 9 | 10-15% |
| Conformance e IGs | 10 | 10-15% |
| **Total** | **75** | **100%** |

---

## Competencia 1: Fundamentos de Interoperabilidad (10 preguntas)

### Pregunta 1

¿Cuál de los siguientes describe mejor la **interoperabilidad semántica**?

A) Dos sistemas pueden conectarse físicamente a través de una red  
B) Dos sistemas pueden intercambiar datos en el mismo formato (ej: JSON)  
C) Dos sistemas interpretan los datos intercambiados de la misma manera  
D) Dos sistemas tienen políticas organizacionales alineadas

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: La interoperabilidad semántica significa que ambos sistemas no solo pueden intercambiar datos (sintáctico), sino que también los interpretan de la misma manera. Por ejemplo, ambos entienden que "gender: male" significa lo mismo.

- A es interoperabilidad técnica
- B es interoperabilidad sintáctica
- D es interoperabilidad organizacional

**Referencia**: Módulo 1 - Niveles de interoperabilidad

</details>

---

### Pregunta 2

¿Cuál es la principal ventaja de FHIR sobre HL7 v2?

A) FHIR es más rápido para procesar mensajes  
B) FHIR usa tecnologías web modernas (REST, JSON) y es más fácil de implementar  
C) FHIR tiene más recursos que HL7 v2 tiene segmentos  
D) FHIR es obligatorio por ley en todos los países

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: La principal ventaja de FHIR es que usa tecnologías web estándar (HTTP, REST, JSON/XML) que los desarrolladores modernos ya conocen, lo que reduce la curva de aprendizaje y facilita la implementación.

- A: La velocidad depende de la implementación, no del estándar
- C: No es una comparación relevante
- D: FHIR no es obligatorio por ley universalmente

**Referencia**: Módulo 1 - Comparación HL7 v2 vs FHIR

</details>

---

### Pregunta 3

En el ecosistema de salud, ¿qué actor es responsable de **pagar** por los servicios médicos?

A) Proveedores de salud (hospitales, clínicas)  
B) Pagadores (aseguradoras, gobierno)  
C) Servicios auxiliares (laboratorios, farmacias)  
D) Pacientes

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Los pagadores (aseguradoras privadas, Medicare, Medicaid, sistemas de salud pública) son los responsables de pagar por los servicios médicos. Los proveedores entregan el servicio, los pacientes lo reciben, y los servicios auxiliares apoyan el proceso.

**Referencia**: Módulo 1 - Actores del ecosistema de salud

</details>

---

### Pregunta 4

¿Cuál estándar usarías para intercambiar **imágenes médicas** (radiografías, CT scans)?

A) HL7 FHIR  
B) HL7 v2  
C) DICOM  
D) IHE XDS

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: DICOM (Digital Imaging and Communications in Medicine) es el estándar específico para imágenes médicas. FHIR puede referenciar imágenes DICOM mediante el recurso ImagingStudy, pero el formato de la imagen en sí es DICOM.

**Referencia**: Módulo 1 - Estándares de interoperabilidad

</details>

---

### Pregunta 5

¿Qué nivel de interoperabilidad permite que dos sistemas **intercambien datos en formato JSON**?

A) Técnico  
B) Sintáctico  
C) Semántico  
D) Organizacional

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: La interoperabilidad sintáctica se refiere a la capacidad de intercambiar datos en un formato común (JSON, XML, etc.). No garantiza que los sistemas interpreten los datos de la misma manera (eso sería semántico).

**Referencia**: Módulo 1 - Niveles de interoperabilidad

</details>

---

### Pregunta 6

En un flujo de referencia de paciente de clínica a hospital, ¿qué recurso FHIR se usa para la **solicitud de referencia**?

A) Encounter  
B) ServiceRequest  
C) Appointment  
D) Communication

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: ServiceRequest se usa para solicitar servicios, incluyendo referencias a especialistas. Encounter representa la visita en sí, Appointment es para agendar citas, y Communication es para mensajes generales.

**Referencia**: Módulo 1 - Flujos clínicos

</details>

---

### Pregunta 7

¿Cuál de las siguientes NO es una característica de FHIR?

A) Basado en recursos modulares  
B) Soporta REST API  
C) Requiere mensajería asíncrona obligatoria  
D) Usa terminologías estándar (LOINC, SNOMED)

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: FHIR NO requiere mensajería asíncrona obligatoria. FHIR soporta múltiples paradigmas: REST (síncrono), mensajería (asíncrono), documentos, y servicios. REST es el más común pero no es obligatorio.

**Referencia**: Módulo 1 - Características de FHIR

</details>

---

### Pregunta 8

¿Qué problema principal resuelve FHIR en el intercambio de datos de salud?

A) Hace que los datos médicos sean completamente seguros  
B) Elimina la necesidad de terminologías estándar  
C) Facilita el intercambio de datos entre sistemas heterogéneos usando estándares web modernos  
D) Reemplaza completamente a HL7 v2 en todos los hospitales

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: FHIR resuelve el problema de interoperabilidad facilitando el intercambio de datos entre sistemas diversos usando tecnologías web estándar (HTTP, REST, JSON). No garantiza seguridad absoluta (A), no elimina terminologías (B), y no ha reemplazado completamente a v2 (D).

**Referencia**: Módulo 1 - Problema que resuelve FHIR

</details>

---

### Pregunta 9

En el contexto de interoperabilidad, ¿qué significa "plug and play"?

A) Los sistemas pueden conectarse físicamente sin configuración  
B) Los sistemas pueden intercambiar datos sin necesidad de mapeos personalizados extensos  
C) Los sistemas se instalan automáticamente  
D) Los sistemas no necesitan autenticación

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: "Plug and play" en interoperabilidad significa que los sistemas pueden intercambiar datos con configuración mínima, sin necesidad de desarrollar mapeos personalizados complejos para cada integración. FHIR facilita esto mediante recursos estandarizados.

**Referencia**: Módulo 1 - Objetivos de FHIR

</details>

---

### Pregunta 10

¿Cuál es el rol de los **reguladores** en el ecosistema de salud?

A) Proveer servicios médicos directamente a pacientes  
B) Pagar por servicios médicos  
C) Establecer políticas, estándares y asegurar cumplimiento normativo  
D) Desarrollar software de salud

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: Los reguladores (FDA, CMS, ministerios de salud) establecen políticas, definen estándares de interoperabilidad, y aseguran que los actores cumplan con regulaciones (HIPAA, GDPR, etc.).

**Referencia**: Módulo 1 - Actores del ecosistema

</details>

---

## Competencia 2: Conceptos Básicos FHIR (18 preguntas)

### Pregunta 11

¿Cuál es la diferencia entre `id` e `identifier` en un recurso FHIR?

A) Son sinónimos, se pueden usar indistintamente  
B) `id` es el identificador técnico del servidor, `identifier` contiene identificadores de negocio externos  
C) `id` es opcional, `identifier` es obligatorio  
D) `id` es para humanos, `identifier` es para sistemas

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `id` es el identificador técnico asignado por el servidor FHIR (ej: "12345"), único en ese servidor. `identifier` contiene identificadores de negocio como número de cédula, MRN del hospital, o número de seguro social. Un recurso tiene un solo `id` pero puede tener múltiples `identifier`.

**Referencia**: Módulo 2 - id vs identifier

</details>

---

### Pregunta 12

¿Qué significa la cardinalidad `1..*` en un elemento FHIR?

A) Opcional, puede repetirse  
B) Obligatorio, solo uno permitido  
C) Obligatorio, puede repetirse  
D) Opcional, solo uno permitido

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: 
- `1` = obligatorio (debe estar presente)
- `*` = puede repetirse múltiples veces

Por ejemplo, `Observation.category` tiene cardinalidad `1..*`, lo que significa que debe tener al menos una categoría, pero puede tener varias.

**Referencia**: Módulo 2 - Cardinalidad

</details>

---

### Pregunta 13

En la arquitectura FHIR de 3 niveles, ¿qué representa el nivel intermedio?

A) Resources (recursos base)  
B) Profiles (perfiles que restringen recursos)  
C) Implementation Guides (guías de implementación)  
D) Extensions (extensiones personalizadas)

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: La arquitectura FHIR tiene 3 niveles:
1. **Resources**: Recursos base definidos en la especificación FHIR
2. **Profiles**: Perfiles que restringen o extienden recursos para casos de uso específicos
3. **Implementation Guides**: Guías que combinan múltiples perfiles para un dominio completo

**Referencia**: Módulo 2 - Arquitectura FHIR

</details>

---

### Pregunta 14

¿Cuál es el propósito del elemento `meta.versionId` en un recurso?

A) Identificar la versión de FHIR usada (R4, R5)  
B) Rastrear versiones del recurso para control de concurrencia  
C) Indicar la versión del software del servidor  
D) Especificar la versión del perfil aplicado

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `meta.versionId` es un identificador único para cada versión de un recurso. Se usa para control de concurrencia optimista con ETags: si dos usuarios intentan actualizar el mismo recurso simultáneamente, el servidor puede detectar el conflicto comparando versionIds.

**Referencia**: Módulo 2 - Versionado de recursos

</details>

---

### Pregunta 15

¿Qué tipo de referencia usarías para vincular un Observation a su Patient cuando **no conoces el ID del servidor**?

A) Referencia simple: `"reference": "Patient/123"`  
B) Referencia condicional: `"reference": "Patient?identifier=12345"`  
C) Referencia lógica: `"identifier": {"system": "...", "value": "12345"}`  
D) Referencia contained

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: Las referencias lógicas usan un `identifier` en lugar de un ID del servidor. Son útiles cuando conoces el identificador de negocio (ej: MRN) pero no el ID técnico del servidor FHIR.

**Referencia**: Módulo 2 - Tipos de referencias

</details>

---

### Pregunta 16

¿Cuándo deberías usar `contained` resources?

A) Siempre que sea posible para mejorar el rendimiento  
B) Cuando el recurso referenciado no tiene sentido fuera del contexto del recurso padre  
C) Nunca, están deprecados en FHIR R4  
D) Solo para recursos de prueba

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Usa `contained` resources cuando el recurso referenciado no tiene identidad independiente y solo tiene sentido en el contexto del recurso padre. Por ejemplo, un Practitioner que solo existe como autor de un documento específico. No abuses de contained porque dificulta las búsquedas.

**Referencia**: Módulo 2 - Referencias y contained

</details>

---

### Pregunta 17

¿Qué elemento FHIR contiene la narrativa legible por humanos de un recurso?

A) `text`  
B) `narrative`  
C) `display`  
D) `description`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: El elemento `text` contiene la narrativa XHTML legible por humanos. Tiene dos sub-elementos:
- `text.status`: generated, extensions, additional, empty
- `text.div`: XHTML con el contenido narrativo

**Referencia**: Módulo 2 - Estructura de recursos

</details>

---

### Pregunta 18

¿Qué significa "Must Support" en un perfil FHIR?

A) El elemento es obligatorio (cardinalidad 1..*)  
B) El sistema debe ser capaz de procesar el elemento si está presente  
C) El elemento debe tener un valor fijo  
D) El elemento no puede ser modificado

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: "Must Support" significa que:
- **Remitente**: Debe enviar el elemento si tiene el dato disponible
- **Receptor**: Debe ser capaz de procesar y almacenar el elemento si lo recibe

No significa que sea obligatorio (eso es cardinalidad), sino que el sistema debe soportarlo.

**Referencia**: Módulo 3 - Must Support

</details>

---

### Pregunta 19

¿Cuál es el formato del elemento `resourceType` en un recurso FHIR?

A) Un número entero  
B) Un string con el nombre del tipo de recurso (ej: "Patient")  
C) Un CodeableConcept  
D) Un URI

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `resourceType` es un string simple que indica el tipo de recurso. Ejemplos: "Patient", "Observation", "Encounter". Es obligatorio en todos los recursos y siempre es el primer elemento.

**Referencia**: Módulo 2 - Estructura de recursos

</details>

---

### Pregunta 20

¿Qué representa una referencia con el formato `"reference": "Patient/123"`?

A) Una referencia relativa al servidor actual  
B) Una referencia absoluta a un servidor externo  
C) Una referencia lógica usando identifier  
D) Una referencia contained

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: `"Patient/123"` es una referencia relativa al servidor actual. Una referencia absoluta incluiría la URL completa: `"https://server.com/fhir/Patient/123"`. Las referencias relativas son más comunes y portables.

**Referencia**: Módulo 2 - Referencias

</details>

---

### Pregunta 21

¿Cuál de los siguientes NO es un elemento estándar en la estructura base de un recurso FHIR?

A) `resourceType`  
B) `id`  
C) `meta`  
D) `author`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: D**

**Explicación**: `author` no es un elemento base de todos los recursos. Los elementos base comunes son:
- `resourceType` (obligatorio)
- `id` (asignado por el servidor)
- `meta` (metadata como versionId, lastUpdated, profile)
- `text` (narrativa)
- `extension` (extensiones)

Cada tipo de recurso tiene sus propios elementos específicos.

**Referencia**: Módulo 2 - Estructura de recursos

</details>

---

### Pregunta 22

¿Qué indica `meta.lastUpdated` en un recurso?

A) La fecha de creación del recurso  
B) La fecha de la última modificación del recurso  
C) La fecha de la última búsqueda del recurso  
D) La fecha de expiración del recurso

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `meta.lastUpdated` es un timestamp que indica cuándo fue la última vez que el recurso fue modificado en el servidor. Se actualiza automáticamente con cada PUT o PATCH.

**Referencia**: Módulo 2 - Versionado de recursos

</details>

---

### Pregunta 23

¿Cuál es la cardinalidad del elemento `Patient.name`?

A) 0..1 (opcional, solo uno)  
B) 1..1 (obligatorio, solo uno)  
C) 0..* (opcional, puede repetirse)  
D) 1..* (obligatorio, puede repetirse)

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: `Patient.name` tiene cardinalidad `0..*`, lo que significa que es opcional pero puede tener múltiples nombres (nombre legal, nombre preferido, alias, etc.). En la práctica, la mayoría de los perfiles (como US Core) lo hacen obligatorio con Must Support.

**Referencia**: Módulo 2 - Recurso Patient

</details>

---

### Pregunta 24

¿Qué elemento usarías para agregar datos personalizados que no están en el recurso base FHIR?

A) `custom`  
B) `extension`  
C) `extra`  
D) `metadata`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `extension` es el mecanismo estándar de FHIR para agregar datos que no están en el recurso base. Cada extensión tiene una `url` que la identifica y un `value[x]` con el dato.

**Referencia**: Módulo 3 - Extensiones

</details>

---

### Pregunta 25

¿Cuál es el propósito del elemento `meta.profile` en un recurso?

A) Indicar el perfil de usuario que creó el recurso  
B) Declarar qué perfiles FHIR el recurso afirma cumplir  
C) Especificar el nivel de seguridad del recurso  
D) Identificar la versión de FHIR usada

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `meta.profile` es un array de URLs que declara qué perfiles el recurso afirma cumplir. Por ejemplo, un Patient puede declarar `"profile": ["http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient"]` para indicar que cumple con US Core Patient.

**Referencia**: Módulo 2 - Metadata

</details>

---

### Pregunta 26

¿Qué significa una cardinalidad de `0..1`?

A) Obligatorio, solo uno  
B) Opcional, solo uno  
C) Obligatorio, puede repetirse  
D) Opcional, puede repetirse

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- `0` = opcional (puede no estar presente)
- `1` = máximo uno (no puede repetirse)

Ejemplo: `Patient.birthDate` tiene cardinalidad `0..1` - es opcional pero si está presente, solo puede haber una fecha de nacimiento.

**Referencia**: Módulo 2 - Cardinalidad

</details>

---

### Pregunta 27

¿Cuál es la diferencia entre una referencia simple y una referencia condicional?

A) Simple usa ID, condicional usa búsqueda  
B) Simple es para recursos locales, condicional es para externos  
C) Simple es más rápida, condicional es más segura  
D) No hay diferencia, son sinónimos

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: 
- **Referencia simple**: Usa el ID del recurso: `"reference": "Patient/123"`
- **Referencia condicional**: Usa parámetros de búsqueda: `"reference": "Patient?identifier=12345"`

Las referencias condicionales son útiles cuando no conoces el ID pero tienes un identificador de negocio.

**Referencia**: Módulo 2 - Tipos de referencias

</details>

---

### Pregunta 28

¿Qué elemento contiene el estado de la narrativa (`text`) en un recurso?

A) `text.status`  
B) `text.state`  
C) `text.mode`  
D) `text.type`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: `text.status` indica cómo se generó la narrativa:
- `generated`: Generada automáticamente de los datos estructurados
- `extensions`: Incluye información de extensiones
- `additional`: Contiene información adicional no en los datos estructurados
- `empty`: No hay narrativa

**Referencia**: Módulo 2 - Narrativa

</details>

---

## Competencia 3: Recursos y Tipos de Datos (18 preguntas)

### Pregunta 29

¿Cuál es la diferencia entre `Coding` y `CodeableConcept`?

A) Son sinónimos  
B) `Coding` es un código único, `CodeableConcept` puede contener múltiples `Coding` del mismo concepto  
C) `Coding` es para códigos numéricos, `CodeableConcept` es para texto  
D) `Coding` es obligatorio, `CodeableConcept` es opcional

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **Coding**: Un código único de un sistema específico (ej: LOINC 85354-9)
- **CodeableConcept**: Puede contener múltiples `Coding` del mismo concepto en diferentes sistemas, más un texto libre

Ejemplo: Un diagnóstico puede tener códigos en SNOMED CT, ICD-10, y texto en español.

**Referencia**: Módulo 3 - CodeableConcept vs Coding

</details>

---

### Pregunta 30

¿Qué sistema de terminología usarías para codificar **resultados de laboratorio**?

A) SNOMED CT  
B) LOINC  
C) ICD-10  
D) RxNorm

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: LOINC (Logical Observation Identifiers Names and Codes) es el estándar para codificar pruebas de laboratorio y observaciones clínicas. Ejemplos:
- 85354-9: Presión arterial
- 2339-0: Glucosa en sangre
- 718-7: Hemoglobina

**Referencia**: Módulo 3 - Terminologías estándar

</details>

---

### Pregunta 31

En un recurso `Observation`, ¿qué elemento contiene el **valor medido**?

A) `value`  
B) `result`  
C) `value[x]`  
D) `measurement`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: `value[x]` es un elemento polimórfico que puede ser de diferentes tipos:
- `valueQuantity`: Para valores numéricos con unidades (ej: 120 mmHg)
- `valueCodeableConcept`: Para valores codificados (ej: positivo/negativo)
- `valueString`: Para valores de texto
- `valueBoolean`, `valueInteger`, `valueRange`, etc.

**Referencia**: Módulo 3 - Recurso Observation

</details>

---

### Pregunta 32

¿Qué tipo de dato usarías para representar **"120 mmHg"** en un Observation?

A) String  
B) Integer  
C) Quantity  
D) CodeableConcept

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: `Quantity` se usa para valores numéricos con unidades. Tiene:
- `value`: 120
- `unit`: "mmHg"
- `system`: "http://unitsofmeasure.org" (UCUM)
- `code`: "mm[Hg]"

**Referencia**: Módulo 3 - Tipo de dato Quantity

</details>

---

### Pregunta 33

¿Cuál es el sistema de terminología estándar para **unidades de medida** en FHIR?

A) LOINC  
B) SNOMED CT  
C) UCUM  
D) ICD-10

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: UCUM (Unified Code for Units of Measure) es el estándar para unidades. Ejemplos:
- `mm[Hg]`: milímetros de mercurio
- `mg/dL`: miligramos por decilitro
- `kg`: kilogramos
- `/min`: por minuto

**Referencia**: Módulo 3 - UCUM

</details>

---

### Pregunta 34

En `Patient.name`, ¿qué elemento contiene el **apellido**?

A) `lastName`  
B) `surname`  
C) `family`  
D) `familyName`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: En `HumanName`:
- `family`: Apellido(s)
- `given`: Nombre(s) de pila (array)
- `prefix`: Prefijos (Dr., Sr.)
- `suffix`: Sufijos (Jr., III)
- `text`: Nombre completo como texto

**Referencia**: Módulo 3 - Tipo de dato HumanName

</details>

---

### Pregunta 35

¿Qué recurso FHIR usarías para representar un **diagnóstico** de un paciente?

A) Observation  
B) Condition  
C) Diagnosis  
D) Problem

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `Condition` se usa para diagnósticos, problemas y condiciones de salud. Tiene elementos clave como:
- `code`: El diagnóstico codificado (SNOMED CT, ICD-10)
- `subject`: Referencia al paciente
- `clinicalStatus`: active, inactive, resolved
- `verificationStatus`: confirmed, provisional, differential

**Referencia**: Módulo 3 - Recurso Condition

</details>

---

### Pregunta 36

¿Cuándo usarías una **extensión** en un recurso FHIR?

A) Siempre que sea posible  
B) Cuando necesitas datos que no están en el recurso base  
C) Solo para datos de prueba  
D) Nunca, están deprecadas

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Usa extensiones cuando necesitas capturar datos que no están en el recurso base de FHIR. Por ejemplo, US Core define extensiones para raza y etnicidad porque no están en Patient base. Solo usa extensiones cuando no existe un elemento estándar que sirva.

**Referencia**: Módulo 3 - Extensiones

</details>

---

### Pregunta 37

¿Qué sistema de terminología usarías para codificar **medicamentos**?

A) LOINC  
B) SNOMED CT  
C) RxNorm  
D) ICD-10

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: RxNorm es el estándar para medicamentos en Estados Unidos. Ejemplos:
- 197361: Metformina 500mg
- 308136: Lisinopril 10mg
- 197381: Amoxicilina 500mg

**Referencia**: Módulo 3 - Terminologías estándar

</details>

---

### Pregunta 38

En un `Observation`, ¿qué elemento vincula la observación con el **paciente**?

A) `patient`  
B) `subject`  
C) `for`  
D) `about`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `subject` es la referencia al paciente (u otro recurso) sobre el cual es la observación. Aunque típicamente es un Patient, también puede ser un Group, Device, o Location.

**Referencia**: Módulo 3 - Recurso Observation

</details>

---

### Pregunta 39

¿Qué tipo de dato representa un **rango de valores** (ej: presión arterial 120-140 mmHg)?

A) Quantity  
B) Range  
C) Period  
D) Interval

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `Range` tiene dos elementos:
- `low`: Quantity con el valor mínimo
- `high`: Quantity con el valor máximo

Se usa para rangos de referencia, rangos normales, etc.

**Referencia**: Módulo 3 - Tipo de dato Range

</details>

---

### Pregunta 40

¿Qué elemento de `Observation` indica **cuándo** se realizó la medición?

A) `date`  
B) `time`  
C) `effective[x]`  
D) `issued`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: `effective[x]` es polimórfico y puede ser:
- `effectiveDateTime`: Momento específico
- `effectivePeriod`: Rango de tiempo
- `effectiveTiming`: Patrón de tiempo
- `effectiveInstant`: Timestamp preciso

`issued` es cuando el resultado fue publicado/reportado, no cuando se midió.

**Referencia**: Módulo 3 - Recurso Observation

</details>

---

### Pregunta 41

¿Qué sistema de terminología usarías para codificar **diagnósticos clínicos**?

A) LOINC  
B) SNOMED CT  
C) ICD-10  
D) Ambos B y C

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: D**

**Explicación**: 
- **SNOMED CT**: Para diagnósticos clínicos detallados (uso clínico)
- **ICD-10**: Para facturación y estadísticas (uso administrativo)

Frecuentemente se usan ambos en un CodeableConcept para el mismo diagnóstico.

**Referencia**: Módulo 3 - Terminologías estándar

</details>

---

### Pregunta 42

En `Encounter`, ¿qué elemento indica el **tipo de encuentro** (ambulatorio, emergencia, hospitalización)?

A) `type`  
B) `class`  
C) `category`  
D) `kind`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `class` es un Coding que indica la clasificación del encuentro:
- `AMB`: Ambulatorio
- `EMER`: Emergencia
- `IMP`: Hospitalización (inpatient)
- `HH`: Home health

`type` contiene códigos más específicos del tipo de visita.

**Referencia**: Módulo 3 - Recurso Encounter

</details>

---

### Pregunta 43

¿Qué tipo de dato usarías para representar un **período de tiempo** (ej: del 2024-01-01 al 2024-01-31)?

A) DateTime  
B) Period  
C) Range  
D) Duration

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `Period` tiene dos elementos:
- `start`: DateTime de inicio
- `end`: DateTime de fin

Se usa en Encounter.period, Condition.onset[x], etc.

**Referencia**: Módulo 3 - Tipo de dato Period

</details>

---

### Pregunta 44

¿Cuál es la estructura de una **extensión** en FHIR?

A) `name` y `value`  
B) `url` y `value[x]`  
C) `system` y `code`  
D) `key` y `data`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Una extensión tiene:
- `url`: URI que identifica la extensión (ej: "http://hl7.org/fhir/us/core/StructureDefinition/us-core-race")
- `value[x]`: El valor de la extensión (puede ser de diferentes tipos)

**Referencia**: Módulo 3 - Extensiones

</details>

---

### Pregunta 45

En `Observation.code`, ¿qué sistema de terminología es más común para **pruebas de laboratorio**?

A) SNOMED CT  
B) LOINC  
C) ICD-10  
D) CPT

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: LOINC es el estándar para codificar pruebas de laboratorio y observaciones clínicas. `Observation.code` típicamente usa LOINC para identificar qué se está midiendo.

**Referencia**: Módulo 3 - Observation y LOINC

</details>

---

### Pregunta 46

¿Qué elemento de `Patient` contiene el **género administrativo**?

A) `sex`  
B) `gender`  
C) `administrativeGender`  
D) `biologicalSex`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `gender` es un elemento de Patient con valores:
- `male`
- `female`
- `other`
- `unknown`

Es el género administrativo, no el sexo biológico (que puede estar en una extensión).

**Referencia**: Módulo 3 - Recurso Patient

</details>

---

## Competencia 4: REST API y Búsquedas (15 preguntas)

### Pregunta 47

¿Qué método HTTP usarías para **crear** un nuevo recurso en un servidor FHIR?

A) GET  
B) POST  
C) PUT  
D) PATCH

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **POST [base]/[type]**: Crea un nuevo recurso (el servidor asigna el ID)
- **PUT [base]/[type]/[id]**: Actualiza un recurso existente o crea con ID específico
- **GET**: Lee recursos
- **PATCH**: Actualización parcial
- **DELETE**: Elimina recursos

**Referencia**: Módulo 4 - Operaciones CRUD

</details>

---

### Pregunta 48

¿Qué código de estado HTTP indica que un recurso fue **creado exitosamente**?

A) 200 OK  
B) 201 Created  
C) 204 No Content  
D) 202 Accepted

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **201 Created**: Recurso creado exitosamente (POST)
- **200 OK**: Operación exitosa general (GET, PUT)
- **204 No Content**: Operación exitosa sin contenido de respuesta (DELETE)
- **202 Accepted**: Solicitud aceptada pero procesamiento pendiente

**Referencia**: Módulo 4 - Códigos de estado HTTP

</details>

---

### Pregunta 49

¿Cómo buscarías pacientes con apellido "García"?

A) `GET [base]/Patient?lastName=García`  
B) `GET [base]/Patient?family=García`  
C) `GET [base]/Patient?name=García`  
D) `GET [base]/Patient?surname=García`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: El parámetro de búsqueda para apellido es `family`. Otros parámetros de nombre:
- `given`: Nombre de pila
- `name`: Busca en cualquier parte del nombre (family o given)

**Referencia**: Módulo 4 - Búsquedas simples

</details>

---

### Pregunta 50

¿Qué prefijo de búsqueda usarías para encontrar pacientes nacidos **después del** 1 de enero de 2000?

A) `birthdate=gt2000-01-01`  
B) `birthdate=after2000-01-01`  
C) `birthdate=>2000-01-01`  
D) `birthdate=gt:2000-01-01`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: Prefijos de búsqueda para comparaciones:
- `eq`: Igual (por defecto)
- `ne`: No igual
- `lt`: Menor que
- `le`: Menor o igual
- `gt`: Mayor que
- `ge`: Mayor o igual

**Referencia**: Módulo 4 - Prefijos de búsqueda

</details>

---

### Pregunta 51

¿Qué modificador de búsqueda usarías para buscar coincidencias **exactas** (case-sensitive)?

A) `:exact`  
B) `:case`  
C) `:sensitive`  
D) `:match`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: Modificadores de búsqueda:
- `:exact`: Coincidencia exacta (case-sensitive)
- `:contains`: Contiene el texto (substring)
- `:missing`: Elemento ausente o presente
- `:not`: Negación

Ejemplo: `name:exact=García` (no encontrará "garcia")

**Referencia**: Módulo 4 - Modificadores de búsqueda

</details>

---

### Pregunta 52

¿Cómo buscarías Observations de un paciente específico **e incluir** el recurso Patient en el resultado?

A) `GET [base]/Observation?subject=Patient/123&include=Patient`  
B) `GET [base]/Observation?subject=Patient/123&_include=Observation:subject`  
C) `GET [base]/Observation?patient=123&_include=Patient`  
D) `GET [base]/Observation?subject=Patient/123&_with=Patient`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `_include` tiene el formato:
```
_include=[ResourceType]:[searchParameter]
```

`_include=Observation:subject` significa "incluir los recursos referenciados por Observation.subject".

**Referencia**: Módulo 4 - _include

</details>

---

### Pregunta 53

¿Qué es una **búsqueda encadenada** (chained search)?

A) Buscar múltiples tipos de recursos simultáneamente  
B) Buscar recursos basándose en propiedades de recursos relacionados  
C) Buscar en múltiples servidores  
D) Buscar con múltiples parámetros

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Búsquedas encadenadas permiten filtrar recursos basándose en propiedades de recursos relacionados.

Ejemplo: `Observation?subject.name=García` busca Observations cuyo paciente (subject) tiene nombre "García".

**Referencia**: Módulo 4 - Búsquedas encadenadas

</details>

---

### Pregunta 54

¿Cómo limitarías los resultados de búsqueda a **10 recursos por página**?

A) `_limit=10`  
B) `_count=10`  
C) `_max=10`  
D) `_pageSize=10`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `_count` especifica el número máximo de recursos por página. El servidor devuelve un Bundle con links de navegación (next, previous) para paginación.

**Referencia**: Módulo 4 - Paginación

</details>

---

### Pregunta 55

¿Qué código de estado HTTP indica que un recurso **no fue encontrado**?

A) 400 Bad Request  
B) 401 Unauthorized  
C) 404 Not Found  
D) 422 Unprocessable Entity

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: Códigos de error comunes:
- **404 Not Found**: Recurso no existe
- **400 Bad Request**: Solicitud malformada
- **401 Unauthorized**: No autenticado
- **403 Forbidden**: No autorizado
- **422 Unprocessable Entity**: Recurso no válido

**Referencia**: Módulo 4 - Códigos de estado HTTP

</details>

---

### Pregunta 56

¿Cómo ordenarías los resultados de búsqueda por **fecha de nacimiento descendente**?

A) `_sort=birthdate:desc`  
B) `_sort=-birthdate`  
C) `_orderBy=birthdate:desc`  
D) `_sort=birthdate&_order=desc`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `_sort` ordena resultados:
- `_sort=birthdate`: Ascendente (por defecto)
- `_sort=-birthdate`: Descendente (prefijo `-`)

Puedes ordenar por múltiples campos: `_sort=-birthdate,name`

**Referencia**: Módulo 4 - Ordenamiento

</details>

---

### Pregunta 57

¿Qué es **reverse chaining** (_has)?

A) Buscar recursos que son referenciados por otros recursos  
B) Buscar en orden inverso  
C) Buscar recursos eliminados  
D) Buscar versiones anteriores de un recurso

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: Reverse chaining busca recursos que son referenciados por otros.

Ejemplo: `Patient?_has:Observation:subject:code=85354-9` busca Patients que tienen Observations con código 85354-9.

**Referencia**: Módulo 4 - Reverse chaining

</details>

---

### Pregunta 58

¿Qué método HTTP usarías para **actualizar** un recurso existente?

A) POST  
B) PUT  
C) PATCH  
D) UPDATE

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **PUT [base]/[type]/[id]**: Actualiza el recurso completo (reemplaza)
- **PATCH [base]/[type]/[id]**: Actualización parcial (solo campos especificados)
- **POST**: Crea nuevos recursos

**Referencia**: Módulo 4 - Operaciones CRUD

</details>

---

### Pregunta 59

¿Cómo buscarías pacientes que **NO tienen** teléfono registrado?

A) `Patient?phone=null`  
B) `Patient?phone:missing=true`  
C) `Patient?phone=empty`  
D) `Patient?phone:absent=true`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: El modificador `:missing` busca elementos ausentes o presentes:
- `:missing=true`: Elemento no está presente
- `:missing=false`: Elemento está presente

**Referencia**: Módulo 4 - Modificador :missing

</details>

---

### Pregunta 60

¿Qué contiene el elemento `link` en un Bundle de resultados de búsqueda?

A) Referencias a recursos relacionados  
B) URLs para navegación de páginas (next, previous, self)  
C) Links a documentación  
D) Vínculos a otros servidores

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `Bundle.link` contiene URLs de navegación:
- `self`: URL de la búsqueda actual
- `next`: Siguiente página
- `previous`: Página anterior
- `first`: Primera página
- `last`: Última página

**Referencia**: Módulo 4 - Paginación

</details>

---

### Pregunta 61

¿Cuál es la diferencia entre `_include` y búsquedas encadenadas?

A) No hay diferencia, son sinónimos  
B) `_include` incluye recursos relacionados, búsquedas encadenadas filtran basándose en ellos  
C) `_include` es más rápido  
D) Búsquedas encadenadas solo funcionan con Patient

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **Búsquedas encadenadas**: Filtran recursos basándose en propiedades de recursos relacionados (ej: `Observation?subject.name=García`)
- **_include**: No filtra, solo incluye recursos relacionados en el resultado (ej: `Observation?code=85354-9&_include=Observation:subject`)

**Referencia**: Módulo 4 - _include vs chaining

</details>

---

## Competencia 5: Bundles y Transacciones (9 preguntas)

### Pregunta 62

¿Cuál es la diferencia entre un Bundle de tipo **transaction** y uno de tipo **batch**?

A) Transaction es más rápido  
B) Transaction es atómico (todo o nada), batch procesa cada operación independientemente  
C) Transaction solo permite crear recursos, batch permite cualquier operación  
D) No hay diferencia

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **Transaction**: Atómico - todas las operaciones tienen éxito o todas fallan (rollback)
- **Batch**: Cada operación se procesa independientemente - algunas pueden tener éxito y otras fallar

Usa transaction cuando las operaciones están relacionadas y deben ser consistentes.

**Referencia**: Módulo 5 - Transaction vs Batch

</details>

---

### Pregunta 63

¿Para qué sirven las **referencias temporales** (urn:uuid:) en una transacción?

A) Para identificar recursos de prueba  
B) Para referenciar recursos que aún no existen en el servidor  
C) Para referencias externas  
D) Para recursos eliminados

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Las referencias temporales permiten referenciar recursos que se crearán en la misma transacción. Por ejemplo, puedes crear un Patient y un Observation que lo referencia usando `urn:uuid:patient-temp-id`. El servidor reemplaza estas referencias con IDs reales después de crear los recursos.

**Referencia**: Módulo 5 - Referencias temporales

</details>

---

### Pregunta 64

¿Cuáles son los 5 tipos de Bundle en FHIR?

A) create, read, update, delete, search  
B) transaction, batch, message, document, searchset  
C) patient, observation, condition, encounter, medication  
D) json, xml, turtle, html, text

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Los 5 tipos de Bundle son:
- **searchset**: Resultados de búsqueda
- **transaction**: Operaciones atómicas
- **batch**: Operaciones independientes
- **document**: Documento clínico
- **message**: Mensaje FHIR

**Referencia**: Módulo 5 - Tipos de Bundle

</details>

---

### Pregunta 65

¿Qué operación especial usarías para **validar** un recurso sin guardarlo?

A) `$check`  
B) `$validate`  
C) `$verify`  
D) `$test`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `$validate` es una operación especial que valida un recurso contra la especificación FHIR y opcionalmente contra un perfil específico, sin guardarlo en el servidor.

Ejemplo: `POST [base]/Patient/$validate`

**Referencia**: Módulo 5 - Operación $validate

</details>

---

### Pregunta 66

¿Qué operación usarías para obtener **todos los datos** relacionados con un paciente?

A) `$getAll`  
B) `$everything`  
C) `$complete`  
D) `$full`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: `$everything` es una operación en Patient que devuelve un Bundle con el paciente y todos los recursos relacionados (Observations, Conditions, Encounters, etc.).

Ejemplo: `GET [base]/Patient/123/$everything`

**Referencia**: Módulo 5 - Operación $everything

</details>

---

### Pregunta 67

En un Bundle transaction, ¿qué elemento indica el **método HTTP** de cada operación?

A) `request.method`  
B) `entry.method`  
C) `operation.type`  
D) `action.verb`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: Cada entrada en un Bundle transaction/batch tiene:
- `request.method`: GET, POST, PUT, DELETE, PATCH
- `request.url`: URL relativa del recurso
- `resource`: El recurso (para POST/PUT)

**Referencia**: Módulo 5 - Estructura de Bundle transaction

</details>

---

### Pregunta 68

¿Qué es una **operación condicional** en FHIR?

A) Una operación que solo se ejecuta si el usuario tiene permisos  
B) Una operación que depende de una condición de búsqueda (ej: crear solo si no existe)  
C) Una operación que se ejecuta condicionalmente según el resultado anterior  
D) Una operación de prueba

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: Operaciones condicionales usan parámetros de búsqueda:
- **Conditional create**: `ifNoneExist` - crear solo si no existe
- **Conditional update**: `ifMatch` - actualizar solo si la versión coincide
- **Conditional delete**: Eliminar recursos que coincidan con búsqueda

**Referencia**: Módulo 5 - Operaciones condicionales

</details>

---

### Pregunta 69

¿Qué tipo de Bundle devuelve una búsqueda FHIR?

A) transaction  
B) batch  
C) searchset  
D) collection

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: C**

**Explicación**: Las búsquedas devuelven un Bundle de tipo `searchset` que contiene:
- `type`: "searchset"
- `total`: Número total de resultados
- `link`: URLs de navegación (next, previous)
- `entry`: Array de recursos encontrados

**Referencia**: Módulo 4 y 5 - Bundle searchset

</details>

---

### Pregunta 70

¿Qué devuelve el servidor después de procesar un Bundle **transaction** exitoso?

A) Un Bundle vacío  
B) Un Bundle con los recursos creados/actualizados y sus IDs  
C) Solo un código de estado HTTP 200  
D) Un OperationOutcome

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: El servidor devuelve un Bundle de tipo `transaction-response` con:
- Cada entrada contiene el recurso creado/actualizado con su ID asignado
- `response.status`: Código de estado HTTP de cada operación
- `response.location`: URL del recurso creado

**Referencia**: Módulo 5 - Transaction response

</details>

---

## Competencia 6: Conformance e Implementation Guides (10 preguntas)

### Pregunta 71

¿Qué es un **CapabilityStatement**?

A) Un recurso que describe las capacidades de un servidor FHIR  
B) Un recurso que describe las habilidades de un profesional  
C) Un documento de certificación  
D) Un perfil de seguridad

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: A**

**Explicación**: CapabilityStatement describe qué puede hacer un servidor FHIR:
- Qué recursos soporta
- Qué operaciones permite (read, search, create, update, delete)
- Qué parámetros de búsqueda acepta
- Qué perfiles implementa

Los clientes pueden consultar `GET [base]/metadata` para obtenerlo.

**Referencia**: Módulo 8 - CapabilityStatement

</details>

---

### Pregunta 72

¿Qué es un **StructureDefinition**?

A) La estructura de una base de datos  
B) Un perfil que define restricciones sobre un recurso FHIR  
C) La arquitectura de un sistema  
D) Un diagrama de clases

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: StructureDefinition es un recurso que define perfiles - restricciones y extensiones sobre recursos base de FHIR. Por ejemplo, US Core Patient es un StructureDefinition que restringe Patient base agregando Must Support, extensiones de raza/etnicidad, etc.

**Referencia**: Módulo 8 - StructureDefinition

</details>

---

### Pregunta 73

¿Qué es **US Core**?

A) Un servidor FHIR de Estados Unidos  
B) Una Implementation Guide con perfiles para interoperabilidad en EE.UU.  
C) Un sistema de terminología  
D) Una librería de JavaScript

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: US Core es una Implementation Guide oficial que define perfiles FHIR para interoperabilidad en Estados Unidos. Incluye perfiles para Patient, Observation, Condition, etc., con Must Support, extensiones, y terminologías requeridas.

**Referencia**: Módulo 8 - US Core

</details>

---

### Pregunta 74

¿Cuál es la diferencia entre **required** y **extensible** binding?

A) No hay diferencia  
B) Required solo permite códigos del ValueSet, extensible permite otros si no hay código apropiado  
C) Required es obligatorio, extensible es opcional  
D) Required es para códigos numéricos, extensible para texto

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: 
- **Required**: SOLO puedes usar códigos del ValueSet (validación falla si usas otros)
- **Extensible**: Debes preferir códigos del ValueSet, pero si no existe uno apropiado, puedes usar otro sistema (validación pasa con warning)

**Referencia**: Módulo 6 y 8 - Binding strength

</details>

---

### Pregunta 75

¿Cómo validarías un recurso Patient contra el perfil **US Core Patient**?

A) `POST [base]/Patient/$validate?profile=us-core`  
B) `POST [base]/Patient/$validate?profile=http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient`  
C) `POST [base]/Patient/$check-profile`  
D) `GET [base]/Patient/123?validate=us-core`

<details>
<summary><strong>Ver respuesta</strong></summary>

**Respuesta correcta: B**

**Explicación**: La operación $validate acepta un parámetro `profile` con la URL canónica del perfil. El servidor valida el recurso contra ese perfil y devuelve un OperationOutcome con errores/warnings.

**Referencia**: Módulo 8 - Validación contra perfiles

</details>

---

## Simulacro Cronometrado

### Instrucciones para Simulacro

1. **Tiempo total**: 90 minutos
2. **Preguntas**: 75 (todas las anteriores)
3. **Tiempo por pregunta**: 72 segundos promedio
4. **Puntuación para aprobar**: 53/75 correctas (70%)

### Cómo Realizar el Simulacro

1. Configura un temporizador de 90 minutos
2. Responde todas las preguntas en orden
3. Marca las preguntas dudosas para revisión
4. No consultes documentación durante el simulacro
5. Al finalizar, revisa tus respuestas y calcula tu puntuación

### Evaluación de Resultados

| Puntuación | Nivel | Recomendación |
|------------|-------|---------------|
| 63-75 (84-100%) | Excelente | Listo para el examen |
| 53-62 (70-83%) | Bueno | Repasa áreas débiles |
| 45-52 (60-69%) | Regular | Necesitas más estudio |
| <45 (<60%) | Insuficiente | Estudia todos los módulos nuevamente |

---

## Análisis de Errores

Después de completar las preguntas, identifica patrones en tus errores:

### Por Competencia

- Si fallaste >30% en una competencia, repasa ese módulo completo
- Si fallaste 20-30%, repasa las secciones específicas donde erraste
- Si fallaste <20%, solo repasa los conceptos específicos

### Por Tipo de Pregunta

- **Conceptuales**: Necesitas entender mejor la teoría
- **Aplicación**: Necesitas más práctica hands-on
- **Análisis**: Necesitas familiarizarte más con JSON de recursos
- **Identificación**: Necesitas memorizar mejor terminologías y códigos

---

## Recursos para Profundizar

Si encontraste temas difíciles, consulta:

- **Especificación FHIR**: https://hl7.org/fhir/R4/
- **US Core IG**: https://www.hl7.org/fhir/us/core/
- **Módulos del workshop**: Repasa los módulos relevantes
- **Servidor de prueba**: Practica en https://hapi.fhir.org

---

## Mensaje Final

Este banco de preguntas está diseñado para prepararte para el examen real. Si puedes responder correctamente >70% de estas preguntas sin consultar, estás listo.

**Recuerda**:
- El examen real tiene preguntas similares en estilo y dificultad
- Practica con tiempo limitado para simular condiciones reales
- Revisa tus errores y aprende de ellos
- Confía en tu preparación

¡Éxito en tu examen! 🎯
