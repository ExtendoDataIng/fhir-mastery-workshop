# 📚 Módulo 4: REST API y Búsquedas

**⏱️ Duración:** 3 horas  
**📊 Nivel:** Intermedio  
**🎯 Enfoque:** Interacción con servidores FHIR mediante REST API

---

## 🎓 Objetivos de Aprendizaje

Al completar este módulo, serás capaz de:

- ✅ Entender operaciones CRUD en FHIR
- ✅ Usar códigos de estado HTTP correctamente
- ✅ Realizar búsquedas con parámetros
- ✅ Usar prefijos y modificadores de búsqueda
- ✅ Implementar _include y _revinclude
- ✅ Manejar paginación y ordenamiento
- ✅ Escribir consultas complejas en Python

---

## 🔄 Operaciones CRUD

### CREATE (POST)

**Crear un nuevo recurso:**

```bash
POST /fhir/Patient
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

**Respuesta exitosa (201 Created):**
```
HTTP/1.1 201 Created
Location: /fhir/Patient/patient-001
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "name": [...],
  "gender": "male",
  "birthDate": "1980-05-15"
}
```

**Python:**
```python
import requests
import json

url = "http://fhir-server.example.com/fhir/Patient"
headers = {"Content-Type": "application/fhir+json"}

patient_data = {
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

response = requests.post(url, json=patient_data, headers=headers)
print(f"Status: {response.status_code}")
print(f"Created ID: {response.json()['id']}")
```

### READ (GET)

**Leer un recurso específico:**

```bash
GET /fhir/Patient/patient-001
```

**Respuesta exitosa (200 OK):**
```
HTTP/1.1 200 OK
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "name": [...],
  "gender": "male",
  "birthDate": "1980-05-15"
}
```

**Python:**
```python
import requests

url = "http://fhir-server.example.com/fhir/Patient/patient-001"
response = requests.get(url)

if response.status_code == 200:
    patient = response.json()
    print(f"Nombre: {patient['name'][0]['given'][0]} {patient['name'][0]['family']}")
else:
    print(f"Error: {response.status_code}")
```

### UPDATE (PUT)

**Actualizar un recurso existente:**

```bash
PUT /fhir/Patient/patient-001
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "name": [
    {
      "family": "García",
      "given": ["Juan", "Carlos"]
    }
  ],
  "gender": "male",
  "birthDate": "1980-05-15"
}
```

**Respuesta exitosa (200 OK):**
```
HTTP/1.1 200 OK
Content-Type: application/fhir+json

{
  "resourceType": "Patient",
  "id": "patient-001",
  "meta": {
    "versionId": "2"
  },
  ...
}
```

**Python:**
```python
import requests

url = "http://fhir-server.example.com/fhir/Patient/patient-001"
headers = {"Content-Type": "application/fhir+json"}

patient_data = {
    "resourceType": "Patient",
    "id": "patient-001",
    "name": [
        {
            "family": "García",
            "given": ["Juan", "Carlos"]
        }
    ],
    "gender": "male",
    "birthDate": "1980-05-15"
}

response = requests.put(url, json=patient_data, headers=headers)
print(f"Status: {response.status_code}")
print(f"Version: {response.json()['meta']['versionId']}")
```

### DELETE (DELETE)

**Eliminar un recurso:**

```bash
DELETE /fhir/Patient/patient-001
```

**Respuesta exitosa (204 No Content):**
```
HTTP/1.1 204 No Content
```

**Python:**
```python
import requests

url = "http://fhir-server.example.com/fhir/Patient/patient-001"
response = requests.delete(url)

if response.status_code == 204:
    print("Paciente eliminado exitosamente")
else:
    print(f"Error: {response.status_code}")
```

---

## 📊 Códigos de Estado HTTP

| Código | Significado | Descripción |
|--------|-----------|-----------|
| **200** | OK | Solicitud exitosa |
| **201** | Created | Recurso creado exitosamente |
| **204** | No Content | Solicitud exitosa, sin contenido |
| **400** | Bad Request | Solicitud inválida |
| **401** | Unauthorized | Autenticación requerida |
| **403** | Forbidden | Acceso denegado |
| **404** | Not Found | Recurso no encontrado |
| **409** | Conflict | Conflicto (ej: versión desactualizada) |
| **422** | Unprocessable Entity | Validación fallida |
| **500** | Internal Server Error | Error del servidor |

---

## 🔍 Búsquedas (Search)

### Búsqueda Simple

**Buscar pacientes por nombre:**

```bash
GET /fhir/Patient?name=García
```

**Buscar pacientes por género:**

```bash
GET /fhir/Patient?gender=male
```

**Buscar pacientes por fecha de nacimiento:**

```bash
GET /fhir/Patient?birthdate=1980-05-15
```

### Búsqueda por Identifier

**Buscar por MRN:**

```bash
GET /fhir/Patient?identifier=http://hospital.example.com/mrn|MRN123456
```

**Buscar por SSN:**

```bash
GET /fhir/Patient?identifier=http://hl7.org/fhir/sid/us-ssn|123-45-6789
```

### Prefijos de Búsqueda

Los prefijos modifican cómo se interpreta el parámetro:

| Prefijo | Operador | Ejemplo |
|---------|----------|---------|
| (ninguno) | Igual | `birthdate=1980-05-15` |
| `eq` | Igual | `birthdate=eq1980-05-15` |
| `ne` | No igual | `birthdate=ne1980-05-15` |
| `lt` | Menor que | `birthdate=lt1980-05-15` |
| `le` | Menor o igual | `birthdate=le1980-05-15` |
| `gt` | Mayor que | `birthdate=gt1980-05-15` |
| `ge` | Mayor o igual | `birthdate=ge1980-05-15` |
| `sa` | Comienza después | `birthdate=sa1980-01-01` |
| `eb` | Termina antes | `birthdate=eb1980-12-31` |
| `ap` | Aproximadamente | `value=ap5.4` |

**Ejemplos:**

```bash
# Pacientes nacidos después de 1980
GET /fhir/Patient?birthdate=gt1980-01-01

# Pacientes nacidos antes de 1990
GET /fhir/Patient?birthdate=lt1990-01-01

# Pacientes nacidos entre 1980 y 1990
GET /fhir/Patient?birthdate=ge1980-01-01&birthdate=le1990-12-31
```

### Modificadores de Búsqueda

Los modificadores cambian cómo se interpreta el parámetro:

| Modificador | Uso | Ejemplo |
|------------|-----|---------|
| `:exact` | Coincidencia exacta | `name:exact=García` |
| `:contains` | Contiene | `name:contains=García` |
| `:missing` | Presente/ausente | `gender:missing=false` |
| `:type` | Tipo de referencia | `general-practitioner:type=Practitioner` |
| `:not` | Negación | `gender:not=male` |

**Ejemplos:**

```bash
# Búsqueda exacta de nombre
GET /fhir/Patient?name:exact=García

# Búsqueda que contiene
GET /fhir/Patient?name:contains=García

# Pacientes sin género especificado
GET /fhir/Patient?gender:missing=true

# Pacientes que no son hombres
GET /fhir/Patient?gender:not=male
```

### Búsquedas Encadenadas (Chained Searches)

Las búsquedas encadenadas permiten consultar recursos basándose en propiedades de recursos relacionados. Hay dos tipos: encadenamiento hacia adelante (forward chaining) y hacia atrás (reverse chaining con `_has`).

#### Encadenamiento Hacia Adelante (Forward Chaining)

Sigue referencias hacia adelante. La sintaxis es: `recurso?parámetro.propiedad=valor`

**Ejemplo 1: Buscar observaciones de pacientes con nombre específico**

```bash
# Observaciones de pacientes con nombre García
GET /fhir/Observation?subject:Patient.name=García
```

**Ejemplo 2: Buscar encuentros de pacientes nacidos en una fecha específica**

```bash
# Encuentros de pacientes nacidos después de 1980
GET /fhir/Encounter?subject:Patient.birthdate=gt1980-01-01
```

**Ejemplo 3: Buscar medicamentos prescritos por un profesional específico**

```bash
# Medicamentos prescritos por profesionales con apellido López
GET /fhir/MedicationRequest?requester:Practitioner.name=López
```

**Python:**
```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar observaciones de pacientes con nombre García
params = {
    "subject:Patient.name": "García"
}

response = requests.get(f"{base_url}/Observation", params=params)
bundle = response.json()

for entry in bundle.get('entry', []):
    obs = entry['resource']
    print(f"Observación: {obs['code']['coding'][0]['display']}")
    print(f"  Paciente: {obs['subject']['reference']}")
```

#### Encadenamiento Hacia Atrás (Reverse Chaining con _has)

Sigue referencias hacia atrás. La sintaxis es: `recurso?_has:recurso-referenciador:parámetro-referencia:parámetro=valor`

**Ejemplo 1: Buscar pacientes que tienen observaciones con código específico**

```bash
# Pacientes que tienen observaciones de glucosa
GET /fhir/Patient?_has:Observation:subject:code=2345-7
```

**Ejemplo 2: Buscar pacientes que tienen encuentros en estado completado**

```bash
# Pacientes con encuentros completados
GET /fhir/Patient?_has:Encounter:subject:status=finished
```

**Ejemplo 3: Buscar profesionales que han prescrito medicamentos**

```bash
# Profesionales que han prescrito medicamentos para hipertensión
GET /fhir/Practitioner?_has:MedicationRequest:requester:medication-code=C0020538
```

**Python:**
```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar pacientes que tienen observaciones de glucosa
params = {
    "_has:Observation:subject:code": "2345-7"
}

response = requests.get(f"{base_url}/Patient", params=params)
bundle = response.json()

for entry in bundle.get('entry', []):
    patient = entry['resource']
    print(f"Paciente: {patient['name'][0]['family']}, {patient['name'][0]['given'][0]}")
```

#### Cuándo Usar Encadenamiento vs _include

| Escenario | Usar | Razón |
|-----------|------|-------|
| Filtrar por propiedades de recursos relacionados | Encadenamiento | Reduce resultados a los que cumplen criterios |
| Incluir recursos relacionados en respuesta | _include | Obtiene datos completos de recursos referenciados |
| Buscar recursos que referencian a otros | _has | Encuentra recursos que apuntan al recurso buscado |
| Obtener datos de múltiples niveles | Encadenamiento + _include | Combina filtrado e inclusión |

**Ejemplo combinado:**

```bash
# Buscar pacientes con observaciones de glucosa e incluir esas observaciones
GET /fhir/Patient?_has:Observation:subject:code=2345-7&_revinclude=Observation:subject
```

---

## 🔗 _include y _revinclude

### _include (Incluir Recursos Referenciados)

Incluye recursos que son referenciados por el recurso principal:

```bash
# Buscar pacientes e incluir sus médicos generales
GET /fhir/Patient?_include=Patient:general-practitioner

# Buscar encuentros e incluir pacientes y profesionales
GET /fhir/Encounter?_include=Encounter:subject&_include=Encounter:participant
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
        "resourceType": "Practitioner",
        "id": "doc-001",
        ...
      }
    }
  ]
}
```

### _revinclude (Incluir Recursos que Referencian)

Incluye recursos que referencian al recurso principal:

```bash
# Buscar pacientes e incluir sus encuentros
GET /fhir/Patient?_revinclude=Encounter:subject

# Buscar organizaciones e incluir sus pacientes
GET /fhir/Organization?_revinclude=Patient:organization
```

---

## 📄 Paginación y Ordenamiento

### Paginación

```bash
# Primeros 10 resultados
GET /fhir/Patient?_count=10

# Página 2 (resultados 11-20)
GET /fhir/Patient?_count=10&_getpages=2

# Usar offset
GET /fhir/Patient?_count=10&_offset=10
```

**Respuesta con paginación:**
```json
{
  "resourceType": "Bundle",
  "type": "searchset",
  "total": 100,
  "link": [
    {
      "relation": "self",
      "url": "http://fhir-server.example.com/fhir/Patient?_count=10"
    },
    {
      "relation": "next",
      "url": "http://fhir-server.example.com/fhir/Patient?_count=10&_getpages=2"
    }
  ],
  "entry": [...]
}
```

### Ordenamiento

```bash
# Ordenar por nombre (ascendente)
GET /fhir/Patient?_sort=name

# Ordenar por nombre (descendente)
GET /fhir/Patient?_sort=-name

# Ordenar por múltiples campos
GET /fhir/Patient?_sort=gender,-birthdate
```

---

## 🐍 Búsquedas en Python

### Búsqueda Simple

```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar pacientes por nombre
response = requests.get(f"{base_url}/Patient", params={"name": "García"})
bundle = response.json()

print(f"Total de resultados: {bundle['total']}")
for entry in bundle.get('entry', []):
    patient = entry['resource']
    print(f"- {patient['name'][0]['given'][0]} {patient['name'][0]['family']}")
```

### Búsqueda Avanzada

```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar pacientes hombres nacidos entre 1980 y 1990
params = {
    "gender": "male",
    "birthdate": "ge1980-01-01",
    "birthdate": "le1990-12-31",
    "_sort": "birthdate",
    "_count": 20
}

response = requests.get(f"{base_url}/Patient", params=params)
bundle = response.json()

for entry in bundle.get('entry', []):
    patient = entry['resource']
    print(f"{patient['name'][0]['family']}, {patient['birthDate']}")
```

### Búsqueda con _include

```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar encuentros e incluir pacientes y profesionales
params = {
    "_include": ["Encounter:subject", "Encounter:participant"],
    "_count": 10
}

response = requests.get(f"{base_url}/Encounter", params=params)
bundle = response.json()

for entry in bundle.get('entry', []):
    resource = entry['resource']
    if resource['resourceType'] == 'Encounter':
        print(f"Encuentro: {resource['id']}")
    elif resource['resourceType'] == 'Patient':
        print(f"  Paciente: {resource['name'][0]['family']}")
    elif resource['resourceType'] == 'Practitioner':
        print(f"  Profesional: {resource['name'][0]['family']}")
```

### Búsqueda con _revinclude

```python
import requests

base_url = "http://fhir-server.example.com/fhir"

# Buscar pacientes e incluir sus encuentros
params = {
    "_revinclude": "Encounter:subject",
    "_count": 5
}

response = requests.get(f"{base_url}/Patient", params=params)
bundle = response.json()

for entry in bundle.get('entry', []):
    resource = entry['resource']
    if resource['resourceType'] == 'Patient':
        print(f"Paciente: {resource['name'][0]['family']}")
    elif resource['resourceType'] == 'Encounter':
        print(f"  Encuentro: {resource['id']} ({resource['status']})")
```

---

## 🔧 Ejemplos con curl

### Crear Paciente

```bash
curl -X POST http://fhir-server.example.com/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d '{
    "resourceType": "Patient",
    "name": [
      {
        "family": "García",
        "given": ["Juan"]
      }
    ],
    "gender": "male",
    "birthDate": "1980-05-15"
  }'
```

### Leer Paciente

```bash
curl -X GET http://fhir-server.example.com/fhir/Patient/patient-001
```

### Actualizar Paciente

```bash
curl -X PUT http://fhir-server.example.com/fhir/Patient/patient-001 \
  -H "Content-Type: application/fhir+json" \
  -d '{
    "resourceType": "Patient",
    "id": "patient-001",
    "name": [
      {
        "family": "García",
        "given": ["Juan", "Carlos"]
      }
    ],
    "gender": "male",
    "birthDate": "1980-05-15"
  }'
```

### Eliminar Paciente

```bash
curl -X DELETE http://fhir-server.example.com/fhir/Patient/patient-001
```

### Buscar Pacientes

```bash
# Búsqueda simple
curl -X GET "http://fhir-server.example.com/fhir/Patient?name=García"

# Búsqueda avanzada
curl -X GET "http://fhir-server.example.com/fhir/Patient?gender=male&birthdate=ge1980-01-01&_sort=birthdate&_count=20"

# Búsqueda con _include
curl -X GET "http://fhir-server.example.com/fhir/Encounter?_include=Encounter:subject&_include=Encounter:participant"
```

---

## 📦 Estructura de Bundle de Búsqueda

```json
{
  "resourceType": "Bundle",
  "id": "bundle-001",
  "type": "searchset",
  "total": 42,
  "link": [
    {
      "relation": "self",
      "url": "http://fhir-server.example.com/fhir/Patient?name=García&_count=10"
    },
    {
      "relation": "next",
      "url": "http://fhir-server.example.com/fhir/Patient?name=García&_count=10&_getpages=2"
    }
  ],
  "entry": [
    {
      "fullUrl": "http://fhir-server.example.com/fhir/Patient/patient-001",
      "resource": {
        "resourceType": "Patient",
        "id": "patient-001",
        "name": [
          {
            "family": "García",
            "given": ["Juan"]
          }
        ],
        "gender": "male",
        "birthDate": "1980-05-15"
      },
      "search": {
        "mode": "match",
        "score": 1.0
      }
    }
  ]
}
```

---

## ⚠️ Errores Comunes

### ❌ Error 1: Olvidar codificar parámetros de búsqueda

**Incorrecto:**
```bash
GET /fhir/Patient?identifier=http://hospital.example.com/mrn|MRN123456
```

**Correcto:**
```bash
GET /fhir/Patient?identifier=http%3A%2F%2Fhospital.example.com%2Fmrn%7CMRN123456
```

**En Python (automático):**
```python
params = {
    "identifier": "http://hospital.example.com/mrn|MRN123456"
}
requests.get(url, params=params)  # Codifica automáticamente
```

### ❌ Error 2: Usar parámetros incorrectos

**Incorrecto:**
```bash
GET /fhir/Patient?first-name=Juan  # ❌ Parámetro no existe
```

**Correcto:**
```bash
GET /fhir/Patient?name=Juan  # ✅ Parámetro correcto
```

### ❌ Error 3: No manejar errores de búsqueda

**Incorrecto:**
```python
response = requests.get(url, params=params)
bundle = response.json()  # ❌ Puede fallar si hay error
```

**Correcto:**
```python
response = requests.get(url, params=params)
if response.status_code == 200:
    bundle = response.json()
else:
    print(f"Error: {response.status_code}")
    print(response.text)
```

### ❌ Error 4: Ignorar paginación

**Incorrecto:**
```python
response = requests.get(url, params={"name": "García"})
# Asume que todos los resultados están en la primera página
```

**Correcto:**
```python
all_results = []
page = 1
while True:
    params = {"name": "García", "_count": 10, "_getpages": page}
    response = requests.get(url, params=params)
    bundle = response.json()
    all_results.extend(bundle.get('entry', []))
    
    # Buscar enlace "next"
    has_next = any(link['relation'] == 'next' for link in bundle.get('link', []))
    if not has_next:
        break
    page += 1
```

---

## ✅ Lista de Verificación de Finalización

Antes de pasar al siguiente módulo, asegúrate de que puedas:

- [ ] Realizar operaciones CRUD (CREATE, READ, UPDATE, DELETE)
- [ ] Entender códigos de estado HTTP
- [ ] Realizar búsquedas simples
- [ ] Usar prefijos de búsqueda (eq, ne, lt, gt, etc.)
- [ ] Usar modificadores de búsqueda (:exact, :contains, :missing)
- [ ] Implementar _include para incluir recursos referenciados
- [ ] Implementar _revinclude para incluir recursos que referencian
- [ ] Manejar paginación correctamente
- [ ] Ordenar resultados de búsqueda
- [ ] Escribir consultas complejas en Python

---

## 📝 Resumen de Conocimientos

### Operaciones CRUD

| Operación | Método | Código Éxito |
|-----------|--------|------------|
| Crear | POST | 201 |
| Leer | GET | 200 |
| Actualizar | PUT | 200 |
| Eliminar | DELETE | 204 |

### Parámetros de Búsqueda Comunes

| Recurso | Parámetro | Ejemplo |
|---------|----------|---------|
| Patient | name | `?name=García` |
| Patient | gender | `?gender=male` |
| Patient | birthdate | `?birthdate=1980-05-15` |
| Patient | identifier | `?identifier=system\|value` |
| Encounter | subject | `?subject=Patient/patient-001` |
| Observation | code | `?code=2823-3` |
| Observation | value-quantity | `?value-quantity=gt5.4` |

---

## 🔗 Recursos Adicionales

- [FHIR Search Specification](https://www.hl7.org/fhir/search.html)
- [FHIR RESTful API](https://www.hl7.org/fhir/http.html)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)

---

## ✅ Verifica tu Comprensión

Responde las siguientes preguntas para evaluar tu comprensión del módulo:

<details>
<summary><strong>Pregunta 1: Códigos de Estado HTTP</strong></summary>

¿Cuál es el código de estado HTTP correcto para cada operación?

a) CREATE: 200, READ: 201, UPDATE: 200, DELETE: 204
b) CREATE: 201, READ: 200, UPDATE: 200, DELETE: 204
c) CREATE: 201, READ: 200, UPDATE: 201, DELETE: 200
d) CREATE: 200, READ: 200, UPDATE: 200, DELETE: 200

**Respuesta correcta:** b) CREATE: 201, READ: 200, UPDATE: 200, DELETE: 204

**Explicación:** 
- CREATE (POST) devuelve 201 Created
- READ (GET) devuelve 200 OK
- UPDATE (PUT) devuelve 200 OK
- DELETE devuelve 204 No Content (sin cuerpo de respuesta)

</details>

<details>
<summary><strong>Pregunta 2: Búsquedas Encadenadas vs _include</strong></summary>

¿Cuál es la diferencia principal entre usar encadenamiento (chained search) y _include?

a) Encadenamiento filtra resultados, _include incluye recursos relacionados en la respuesta
b) Encadenamiento incluye recursos, _include filtra resultados
c) Son exactamente lo mismo, solo diferente sintaxis
d) Encadenamiento solo funciona con Patient, _include con cualquier recurso

**Respuesta correcta:** a) Encadenamiento filtra resultados, _include incluye recursos relacionados en la respuesta

**Explicación:**
- Encadenamiento: `Observation?subject:Patient.name=García` → Filtra observaciones de pacientes con nombre García
- _include: `Patient?_include=Patient:general-practitioner` → Incluye los médicos referenciados en la respuesta

</details>

<details>
<summary><strong>Pregunta 3: Modificadores de Búsqueda</strong></summary>

¿Cuál es la diferencia entre `:exact` y `:contains`?

a) `:exact` busca coincidencias parciales, `:contains` busca coincidencias exactas
b) `:exact` busca coincidencias exactas, `:contains` busca si el valor contiene la cadena
c) No hay diferencia, son sinónimos
d) `:exact` solo funciona con números, `:contains` con texto

**Respuesta correcta:** b) `:exact` busca coincidencias exactas, `:contains` busca si el valor contiene la cadena

**Explicación:**
- `name:exact=García` → Solo pacientes con nombre exactamente "García"
- `name:contains=García` → Pacientes cuyo nombre contiene "García" (ej: "García López")

</details>

<details>
<summary><strong>Pregunta 4: Paginación</strong></summary>

¿Cómo implementarías correctamente la paginación para obtener todos los resultados de una búsqueda?

a) Hacer una sola solicitud sin parámetros de paginación
b) Usar `_count` para establecer el tamaño de página y verificar el enlace "next" en la respuesta
c) Usar `_offset` sin `_count`
d) Hacer múltiples solicitudes sin verificar si hay más páginas

**Respuesta correcta:** b) Usar `_count` para establecer el tamaño de página y verificar el enlace "next" en la respuesta

**Explicación:**
- `_count=10` establece 10 resultados por página
- La respuesta incluye un enlace "next" si hay más páginas
- Debes iterar hasta que no haya enlace "next"

</details>

<details>
<summary><strong>Pregunta 5: Reverse Chaining con _has</strong></summary>

¿Cuál es la sintaxis correcta para buscar pacientes que tienen observaciones con código específico?

a) `Patient?Observation:subject:code=2345-7`
b) `Patient?_has:Observation:subject:code=2345-7`
c) `Observation?Patient:code=2345-7`
d) `Patient?_revinclude:Observation:code=2345-7`

**Respuesta correcta:** b) `Patient?_has:Observation:subject:code=2345-7`

**Explicación:**
- `_has` permite búsquedas inversas (reverse chaining)
- Sintaxis: `recurso?_has:recurso-referenciador:parámetro-referencia:parámetro=valor`
- En este caso: busca Pacientes que tienen Observaciones donde el subject es el paciente y el code es 2345-7

</details>

---

**¡Felicidades! Has completado el Módulo 4 de REST API y Búsquedas.** 🎉

Ahora estás listo para el **Módulo 5: Bundles, Transacciones y Operaciones**, donde aprenderás a trabajar con múltiples recursos en una sola solicitud.
