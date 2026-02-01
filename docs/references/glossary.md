# 📚 Glosario de Términos FHIR

## A

**Attribute** (Atributo)
Propiedad o característica de un recurso FHIR. Ejemplo: `name`, `birthDate`, `gender` en Patient.

**Authentication** (Autenticación)
Proceso de verificar la identidad de un usuario o aplicación. En FHIR: OAuth2, Basic Auth, SAML.

**Authorization** (Autorización)
Proceso de determinar qué acciones puede realizar un usuario autenticado. En FHIR: SMART on FHIR.

---

## B

**Backbone Element** (Elemento Backbone)
Elemento complejo dentro de un recurso que contiene múltiples propiedades. Ejemplo: `contact` en Patient.

**Base64** (Codificación Base64)
Método de codificación para datos binarios en texto. Usado en FHIR para documentos PDF, imágenes.

**Bundle** (Paquete)
Recurso contenedor que agrupa múltiples recursos. Tipos: `transaction`, `batch`, `document`, `message`, `searchset`.

---

## C

**Cardinality** (Cardinalidad)
Especifica cuántas veces puede aparecer un elemento:
- `0..1` - Opcional, máximo uno
- `1..1` - Obligatorio, exactamente uno
- `0..*` - Opcional, múltiples
- `1..*` - Obligatorio, al menos uno

**Clinical Safety** (Seguridad Clínica)
Garantías de que los datos FHIR son seguros para uso clínico. Incluye validación, auditoría, integridad.

**Coding** (Codificación)
Representación de un concepto usando un sistema de códigos. Ejemplo: SNOMED CT, LOINC, ICD-10.

**CodeableConcept** (Concepto Codificable)
Estructura que permite múltiples codificaciones del mismo concepto. Incluye `coding` y `text`.

**Conformance** (Conformidad)
Cumplimiento de un recurso con un perfil FHIR específico. Validado mediante CapabilityStatement.

**CORS** (Cross-Origin Resource Sharing)
Mecanismo que permite solicitudes HTTP desde diferentes orígenes. Importante para aplicaciones web.

---

## D

**Data Element** (Elemento de Datos)
Unidad básica de información en FHIR. Ejemplo: `Patient.name`, `Observation.value`.

**Differential** (Diferencial)
Descripción de cambios en un perfil respecto a su base. Usado en StructureDefinition.

**Discriminator** (Discriminador)
Elemento que distingue entre diferentes tipos en una elección. Ejemplo: `value[x]` en Observation.

**Document** (Documento)
Bundle de tipo `document` que contiene un Composition como primer recurso.

---

## E

**Element** (Elemento)
Componente básico de un recurso FHIR. Puede ser simple (string, integer) o complejo (CodeableConcept).

**Encounter** (Encuentro)
Recurso que representa una interacción entre paciente y proveedor de salud.

**Endpoint** (Punto Final)
URL de un servidor FHIR. Ejemplo: `https://fhir.example.com/fhir/`.

**Extension** (Extensión)
Mecanismo para agregar información adicional a un recurso sin modificar su estructura base.

---

## F

**FHIR** (Fast Healthcare Interoperability Resources)
Estándar de HL7 para intercambio de datos de salud. Basado en REST, JSON/XML.

**FullUrl** (URL Completa)
URL única de un recurso en un Bundle. Puede ser absoluta o relativa (urn:uuid:).

**Functional Status** (Estado Funcional)
Capacidad de un paciente para realizar actividades diarias. Representado en Observation.

---

## G

**Gender** (Género)
Atributo de Patient. Valores: `male`, `female`, `other`, `unknown`.

**Global** (Global)
Elemento que se aplica a todos los recursos. Ejemplo: `meta`, `id`, `resourceType`.

---

## H

**HL7** (Health Level 7)
Organización que desarrolla estándares de salud. FHIR es su estándar más moderno.

**HTTP Method** (Método HTTP)
Operación en REST: GET (leer), POST (crear), PUT (actualizar), DELETE (eliminar), PATCH (actualizar parcial).

---

## I

**Identifier** (Identificador)
Código único que identifica un recurso. Ejemplo: MRN (Medical Record Number), SSN.

**ICD-10** (Clasificación Internacional de Enfermedades)
Sistema de códigos para diagnósticos. Ejemplo: `E11.9` para diabetes tipo 2.

**Invariant** (Invariante)
Regla que debe cumplirse en un recurso. Validada durante conformidad.

---

## J

**JSON** (JavaScript Object Notation)
Formato de datos usado en FHIR. Alternativa a XML.

---

## K

**Key** (Clave)
Identificador único en un diccionario o mapa. En FHIR: `id`, `identifier`.

---

## L

**LOINC** (Logical Observation Identifiers Names and Codes)
Sistema de códigos para observaciones de laboratorio. Ejemplo: `2345-7` para glucosa.

**Literal** (Literal)
Valor exacto sin interpretación. Ejemplo: `"male"` es un literal de género.

---

## M

**Mapping** (Mapeo)
Correspondencia entre elementos de diferentes estándares. Ejemplo: FHIR a HL7 v2.

**Meta** (Metadatos)
Información sobre un recurso: `versionId`, `lastUpdated`, `profile`, `security`.

**Modifier** (Modificador)
Parámetro de búsqueda que cambia el significado. Ejemplo: `name:exact` para búsqueda exacta.

**Multiplicity** (Multiplicidad)
Sinónimo de cardinalidad. Especifica cuántas veces puede aparecer un elemento.

---

## N

**Narrative** (Narrativa)
Representación legible por humanos de un recurso. Contenida en `text`.

**Nested** (Anidado)
Elemento dentro de otro elemento. Ejemplo: `contact` dentro de `Patient`.

---

## O

**Observation** (Observación)
Recurso que representa mediciones clínicas: signos vitales, resultados de laboratorio.

**OperationOutcome** (Resultado de Operación)
Recurso que contiene información sobre el resultado de una operación. Incluye errores y advertencias.

**Ontology** (Ontología)
Sistema de conceptos y relaciones. SNOMED CT es una ontología médica.

---

## P

**Patient** (Paciente)
Recurso que representa a una persona que recibe atención de salud.

**Practitioner** (Profesional)
Recurso que representa a un profesional de la salud: médico, enfermero, etc.

**Prefix** (Prefijo)
Modificador de búsqueda: `eq` (igual), `ne` (no igual), `lt` (menor), `gt` (mayor), `le`, `ge`.

**Profile** (Perfil)
Restricción de un recurso FHIR para un caso de uso específico. Definido en StructureDefinition.

**Primitive** (Primitivo)
Tipo de dato simple: string, integer, boolean, date, dateTime, etc.

---

## Q

**Query** (Consulta)
Búsqueda de recursos usando parámetros. Ejemplo: `GET /Patient?name=John`.

---

## R

**Reference** (Referencia)
Enlace a otro recurso. Puede ser absoluta o relativa. Ejemplo: `Patient/123`.

**RESTful** (Basado en REST)
Arquitectura que usa HTTP para operaciones CRUD. FHIR es RESTful.

**Resource** (Recurso)
Unidad fundamental de FHIR. Ejemplo: Patient, Observation, Encounter.

**ResourceType** (Tipo de Recurso)
Clasificación de un recurso. Ejemplo: `Patient`, `Observation`, `Encounter`.

---

## S

**Search Parameter** (Parámetro de Búsqueda)
Criterio para filtrar recursos. Ejemplo: `name`, `birthdate`, `gender`.

**Slice** (Segmento)
Restricción de un elemento repetido. Ejemplo: múltiples `identifier` con diferentes `use`.

**SMART on FHIR** (SMART en FHIR)
Estándar para aplicaciones de salud que usan FHIR. Incluye autenticación y autorización.

**SNOMED CT** (Systematized Nomenclature of Medicine Clinical Terms)
Sistema de códigos clínicos. Ejemplo: `73211009` para diabetes mellitus.

**Status** (Estado)
Atributo que indica el estado de un recurso. Ejemplo: `active`, `inactive`, `completed`.

**StructureDefinition** (Definición de Estructura)
Recurso que define la estructura de otro recurso o perfil.

---

## T

**Terminology** (Terminología)
Sistema de códigos y conceptos. Ejemplo: SNOMED CT, LOINC, ICD-10.

**Transaction** (Transacción)
Bundle de tipo `transaction` que agrupa múltiples operaciones atómicas.

**Type** (Tipo)
Clasificación de un elemento. Ejemplo: `string`, `CodeableConcept`, `Reference`.

---

## U

**UCUM** (Unified Code for Units of Measure)
Sistema de códigos para unidades de medida. Ejemplo: `mg/dL` para glucosa.

**URI** (Uniform Resource Identifier)
Identificador único de un recurso. Ejemplo: `http://snomed.info/sct`.

**URL** (Uniform Resource Locator)
Dirección de un recurso en internet. Ejemplo: `https://fhir.example.com/Patient/123`.

---

## V

**Validation** (Validación)
Proceso de verificar que un recurso cumple con su definición. Incluye tipos, cardinalidad, invariantes.

**Value Set** (Conjunto de Valores)
Colección de códigos permitidos para un elemento. Ejemplo: códigos de género.

**Versioning** (Versionado)
Control de cambios en recursos. FHIR soporta `versionId` en `meta`.

---

## W

**Workflow** (Flujo de Trabajo)
Secuencia de pasos en un proceso clínico. Representado mediante recursos y referencias.

---

## X

**XML** (eXtensible Markup Language)
Formato de datos alternativo a JSON en FHIR.

---

## Z

**Zero-based Indexing** (Indexación Basada en Cero)
Convención donde el primer elemento tiene índice 0. Usado en arrays FHIR.

---

## 🔗 Acrónimos Comunes

| Acrónimo | Significado | Ejemplo |
|----------|-------------|---------|
| **API** | Application Programming Interface | REST API de FHIR |
| **CRUD** | Create, Read, Update, Delete | Operaciones básicas |
| **EHR** | Electronic Health Record | Sistema de historia clínica |
| **EMR** | Electronic Medical Record | Registro médico electrónico |
| **HL7** | Health Level 7 | Estándar de salud |
| **HTTP** | HyperText Transfer Protocol | Protocolo web |
| **ICD** | International Classification of Diseases | Clasificación de enfermedades |
| **JSON** | JavaScript Object Notation | Formato de datos |
| **JWT** | JSON Web Token | Token de autenticación |
| **LOINC** | Logical Observation Identifiers Names and Codes | Códigos de observaciones |
| **MRN** | Medical Record Number | Número de historia clínica |
| **OAuth** | Open Authorization | Protocolo de autorización |
| **REST** | Representational State Transfer | Arquitectura web |
| **SNOMED** | Systematized Nomenclature of Medicine | Códigos clínicos |
| **SSN** | Social Security Number | Número de seguro social |
| **UCUM** | Unified Code for Units of Measure | Códigos de unidades |
| **URI** | Uniform Resource Identifier | Identificador único |
| **URL** | Uniform Resource Locator | Dirección web |
| **XML** | eXtensible Markup Language | Formato de datos |

---

## 📖 Recursos Adicionales

- **Especificación FHIR**: http://hl7.org/fhir/
- **Terminología FHIR**: http://hl7.org/fhir/terminologies.html
- **Perfiles Comunes**: http://hl7.org/fhir/profiles.html
- **Ejemplos FHIR**: http://hl7.org/fhir/examples.html

