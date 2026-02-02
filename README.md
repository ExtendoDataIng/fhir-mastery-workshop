# FHIR Mastery Workshop

**Versión actual**: 1.0.0  
**Última actualización**: 31 enero 2026  
**Nivel**: Intermedio (requiere experiencia en HTTP, APIs REST, Python, Cloud)

---

## 📖 Descripción

Programa intensivo de capacitación en **HL7 FHIR R4**: de cero a producción en 24-30 horas.

Este curso está diseñado para ingenieros con experiencia en Cloud, HTTP y Python que necesitan dominar interoperabilidad sanitaria rápidamente. Incluye:

- ✅ **8 módulos teórico-prácticos** con ejercicios hands-on
- ✅ **3 proyectos express** (CLI tools, API REST + pipeline, Web app)
- ✅ **Scripts listos para usar** en Python
- ✅ **Soporte para múltiples servidores FHIR** (HAPI local, Cloud Run, GCP Healthcare API)
- ✅ **Simulación de entornos reales** (hospitales, clínicas, labs)
- ✅ **Demo-ready** con visualizaciones interactivas

---

## 👥 Público Objetivo

### ¿Para quién es este curso?

Este workshop está diseñado para:

- **Ingenieros de software** que necesitan implementar interoperabilidad en salud
- **Arquitectos de soluciones** diseñando sistemas de salud modernos
- **Desarrolladores backend/fullstack** trabajando en healthtech
- **Ingenieros DevOps/Cloud** desplegando infraestructura FHIR
- **Technical leads** evaluando FHIR para sus organizaciones

### Perfiles Ideales

| Perfil | Experiencia Requerida | Beneficio del Curso |
|--------|----------------------|---------------------|
| **Backend Developer** | Python, REST APIs, bases de datos | Implementar APIs FHIR conformes |
| **Cloud Engineer** | GCP/AWS, Docker, infraestructura | Desplegar y operar servidores FHIR |
| **Integration Engineer** | ETL, pipelines de datos, APIs | Integrar sistemas legacy con FHIR |
| **Fullstack Developer** | Frontend + backend, APIs | Construir aplicaciones clínicas completas |
| **Solutions Architect** | Diseño de sistemas, arquitectura | Diseñar arquitecturas de interoperabilidad |

### Prerrequisitos Técnicos

**Obligatorios:**
- Programación en Python (nivel intermedio)
- Experiencia con HTTP y APIs REST
- Conocimiento de JSON
- Familiaridad con línea de comandos

**Recomendados:**
- Docker y contenedores
- Git para control de versiones
- Cloud computing (GCP, AWS, o Azure)
- Bases de datos relacionales

**NO necesitas:**
- Experiencia previa con FHIR o HL7
- Conocimientos clínicos profundos
- Experiencia con sistemas EHR

---

## 🎓 Certificación HL7 FHIR

### Preparación para Certificación Oficial

Este workshop te prepara para el **HL7 FHIR Foundational Implementer Exam**, la certificación oficial de HL7 International que valida tus conocimientos en FHIR.

#### Cobertura del Examen

| Competencia del Examen | Cobertura en Workshop | Módulo(s) |
|------------------------|----------------------|-----------|
| Fundamentos de interoperabilidad (10-15%) | ✅ Completo | Módulo 1 |
| Conceptos básicos FHIR (20-25%) | ✅ Completo | Módulos 2, 8 |
| Recursos y tipos de datos (20-25%) | ✅ Completo | Módulo 3 |
| REST API y búsquedas (15-20%) | ✅ Completo | Módulo 4 |
| Bundles y transacciones (10-15%) | ✅ Completo | Módulo 5 |
| Conformance e IGs (10-15%) | ✅ Completo | Módulos 6, 8 |

**Preparación estimada**: Si completas el workshop + track de certificación, estarás preparado en ~30-35 horas totales.

#### Track de Certificación Incluido

El workshop incluye un **track adicional de certificación** con:

- **[Módulo 8: Conformance e Implementation Guides](docs/certification/08-conformance-ig.md)** (2h)
  - CapabilityStatement en profundidad
  - StructureDefinition: cómo leer perfiles
  - Implementation Guides (US Core, IPA)
  - Validación contra perfiles

- **[Banco de 75 Preguntas de Práctica](docs/certification/practice-questions.md)**
  - Organizadas por competencia del examen
  - Formato similar al examen real
  - Respuestas con explicaciones detalladas

- **[Guía de Preparación para el Examen](docs/certification/exam-prep.md)**
  - Formato del examen y requisitos técnicos
  - Estrategias de estudio efectivas
  - Gestión del tiempo durante el examen
  - Errores comunes a evitar

- **[Checklist de Estudio](docs/certification/study-checklist.md)**
  - Autoevaluación por competencia
  - Plan de estudio de 8-12 horas
  - Mapeo a módulos del workshop

#### Información del Examen

- **Nombre**: HL7 FHIR Foundational Implementer
- **Formato**: 60 preguntas de opción múltiple
- **Duración**: 90 minutos
- **Modalidad**: Online proctored (supervisado remotamente)
- **Puntuación mínima**: 70% (42/60 correctas)
- **Costo**: $395 USD ($295 para miembros HL7)
- **Vigencia**: 3 años

**Más información**: [Track de Certificación Completo](docs/certification/README.md)

---

## 🎯 Objetivos de Aprendizaje

Al finalizar este curso, podrás:

1. Explicar qué problemas resuelve FHIR y cómo encaja en el ecosistema de interoperabilidad
2. Modelar flujos clínicos usando recursos FHIR estándar
3. Implementar APIs FHIR conformes con R4
4. Consumir y transformar datos desde/hacia FHIR
5. Validar recursos contra perfiles (US Core, etc.)
6. Autenticar y autorizar con SMART on FHIR y OAuth 2.0
7. Desplegar y operar servidores FHIR (HAPI, GCP)
8. Construir aplicaciones clínicas básicas

---

## 📋 Requisitos Previos

### Conocimientos
- [x] Programación en Python (nivel intermedio)
- [x] HTTP, APIs REST, JSON
- [x] Docker y contenedores
- [x] Git (nivel básico)
- [x] Cloud computing (GCP, AWS, o Azure - conceptos generales)
- [x] Linux/Unix command line

### No es necesario
- ❌ Experiencia previa con FHIR o HL7
- ❌ Conocimientos clínicos profundos
- ❌ Experiencia con EHR systems

### Software y herramientas
- Python 3.10 o superior
- Docker Desktop / Docker Engine
- Git
- Editor de código (VS Code recomendado)
- Cliente HTTP (curl, httpie, Postman, o Insomnia)
- Cuenta de Google Cloud Platform (con créditos gratuitos)
- (Opcional) Node.js 18+ para proyecto web

---

## 🗂️ Estructura del Curso

### Módulos

| # | Módulo | Duración | Descripción |
|---|--------|----------|-------------|
| 0 | [Setup y Preparación](docs/modules/00-setup.md) | 1h | Instalación de HAPI FHIR, GCP Healthcare API, tooling |
| 1 | [Interoperabilidad en Salud](docs/modules/01-interoperability.md) | 2h | Problema, actores, flujos, estándares |
| 2 | [FHIR Fundamentos](docs/modules/02-fhir-fundamentals.md) | 3h | Recursos, estructura, referencias |
| 3 | [Recursos y Modelado](docs/modules/03-resources-modeling.md) | 3h | CodeableConcept, extensions, perfiles |
| 4 | [REST API y Búsquedas](docs/modules/04-rest-api-search.md) | 3h | CRUD, search parameters, paginación |
| 5 | [Bundles y Transacciones](docs/modules/05-bundles-transactions.md) | 2h | Transaction bundles, batch, operaciones |
| 6 | [Terminología y Validación](docs/modules/06-terminology-validation.md) | 2h | LOINC, SNOMED, ValueSets, validación |
| 7 | [Seguridad y Autenticación](docs/modules/07-security-auth.md) | 2h | SMART on FHIR, OAuth, audit |

**Total teoría**: ~18 horas

### Proyectos

| # | Proyecto | Duración | Descripción |
|---|----------|----------|-------------|
| 1 | [CLI Tools Suite](docs/projects/01-cli-tools.md) | 4h | Scripts Python para create, search, validate, bulk load |
| 2 | [API REST + Pipeline](docs/projects/02-api-pipeline.md) | 6h | FastAPI + ingesta CSV/legacy → FHIR |
| 3 | [Web App Clínica](docs/projects/03-web-app.md) | 8h | Dashboard con visualizaciones, React + FastAPI |

**Total proyectos**: ~18 horas

---

## 🚀 Inicio Rápido

### 1. Clonar el repositorio

```bash
git clone git@github.com:didierfallas/fhir-mastery-workshop.git
cd fhir-mastery-workshop
```

### 2. Crear tu sesión de training

Cada alumno/sesión debe trabajar en una rama independiente:

```bash
# Formato: training-session/YYYY-MM-NOMBRE
git checkout -b training-session/2026-01-juan
```

### 3. Ejecutar setup automático

```bash
chmod +x setup.sh
./setup.sh
```

Este script:
- ✅ Crea entorno virtual Python
- ✅ Instala dependencias
- ✅ Configura archivo `.env`
- ✅ Verifica Docker
- ✅ Inicia HAPI FHIR local
- ✅ Verifica conectividad con GCP (si está configurado)

### 4. Activar entorno virtual

```bash
source .venv/bin/activate
```

### 5. Verificar instalación

```bash
# Test HAPI FHIR local
curl http://localhost:8080/fhir/metadata

# Test Python FHIR client
python examples/scripts/00-test-connection.py
```

### 6. Comenzar Módulo 0

Lee [docs/modules/00-setup.md](docs/modules/00-setup.md) y completa el setup.

---

## 🏗️ Arquitectura del Curso

### Servidores FHIR disponibles

Este curso soporta múltiples instancias FHIR para simular entornos reales:

| Servidor | Propósito | URL | Configuración |
|----------|-----------|-----|---------------|
| **HAPI Local (Hospital)** | Servidor principal de práctica | `http://localhost:8080/fhir` | [Docker Compose](infrastructure/docker/hapi-fhir/) |
| **HAPI Cloud Run (Clínica)** | Servidor remoto, simulación clínica | Variable por usuario | Desplegar con [script](infrastructure/docker/deploy-to-cloudrun.sh) |
| **GCP Healthcare API (Lab)** | Servicio gestionado, labs/imágenes | `https://healthcare.googleapis.com/v1/...` | [Setup GCP](docs/setup/gcp-healthcare-api.md) |

**Casos de uso**:
- **Hospital**: HAPI local → datos de pacientes, encounters, medicamentos
- **Clínica**: HAPI Cloud Run → citas, atención ambulatoria
- **Laboratorio**: GCP Healthcare API → órdenes de lab, resultados, diagnósticos

### Flujos de integración

```
┌─────────────────┐         ┌──────────────────┐
│   Clínica       │ ──────> │   Hospital       │
│ (HAPI Cloud)    │  Refiere│ (HAPI Local)     │
│ - Appointments  │ paciente│ - Encounters     │
│ - Observations  │         │ - Conditions     │
└─────────────────┘         └────────┬─────────┘
                                     │ Ordena
                                     │ estudios
                                     ▼
                            ┌──────────────────┐
                            │   Laboratorio    │
                            │ (GCP Healthcare) │
                            │ - ServiceRequest │
                            │ - DiagnosticRpt  │
                            └──────────────────┘
```

---

## 📂 Estructura del Repositorio

```
fhir-mastery-workshop/
├── README.md                   # Este archivo
├── VERSION                     # Versión del curso (semver)
├── CHANGELOG.md                # Historial de cambios
├── .gitignore
├── requirements.txt            # Dependencias Python
├── .env.template               # Template de configuración
├── setup.sh                    # Script de setup automático
│
├── docs/                       # Documentación del curso
│   ├── modules/                # Guías de módulos teóricos
│   │   ├── 00-setup.md
│   │   ├── 01-interoperability.md
│   │   ├── ...
│   │   └── 07-security-auth.md
│   ├── projects/               # Especificaciones de proyectos
│   │   ├── 01-cli-tools.md
│   │   ├── 02-api-pipeline.md
│   │   └── 03-web-app.md
│   ├── checklists/             # Checklists de progreso
│   │   ├── module-completion.md
│   │   └── project-completion.md
│   ├── references/             # Referencias rápidas
│   │   ├── fhir-resources-quick-ref.md
│   │   ├── search-parameters.md
│   │   ├── common-errors.md
│   │   └── troubleshooting.md
│   └── setup/                  # Guías de setup detalladas
│       ├── hapi-fhir-local.md
│       ├── hapi-fhir-cloudrun.md
│       └── gcp-healthcare-api.md
│
├── templates/                  # Plantillas reutilizables
│   ├── resources/              # JSON templates de FHIR resources
│   │   ├── patient.json
│   │   ├── observation.json
│   │   └── ...
│   └── code/                   # Code skeletons
│       ├── fhir_client.py
│       └── transformer.py
│
├── examples/                   # Ejemplos de código
│   ├── scripts/                # Scripts Python por módulo
│   │   ├── 00-test-connection.py
│   │   ├── 01-create-patient.py
│   │   ├── 02-create-encounter-observations.py
│   │   └── ...
│   └── payloads/               # Ejemplos de FHIR resources
│       ├── patients/
│       ├── observations/
│       └── bundles/
│
├── projects/                   # Código de proyectos
│   ├── cli-tools/
│   ├── api-pipeline/
│   └── web-app/
│
├── infrastructure/             # Infraestructura
│   ├── docker/
│   │   ├── hapi-fhir/          # Docker Compose HAPI local
│   │   │   ├── docker-compose.yml
│   │   │   └── application.yaml
│   │   ├── multi-instance/     # Multiple HAPI instances
│   │   │   └── docker-compose.yml
│   │   └── deploy-to-cloudrun.sh
│   └── gcp/
│       ├── setup-healthcare-api.sh
│       └── terraform/          # (Opcional) IaC
│
└── workspace/                  # Directorio de trabajo (ignorado en git)
    └── .gitkeep
```

---

## 🎓 Metodología de Aprendizaje

### Por cada módulo

1. **Leer "Lo mínimo que necesitas saber"** (10 min)
2. **Ejecutar ejercicio práctico** (20-40 min)
3. **Verificar criterios de finalización** (5 min)
4. **Marcar checklist** (1 min)

### Principio: "Aprender haciendo"

- 🚫 **No leer teoría en exceso**
- ✅ **Leer concepto → escribir código → validar**
- ✅ **Iterar rápidamente**

### Errores comunes

Cada módulo lista trampas típicas para que las evites desde el inicio.

### Progreso

Usa las checklists en `docs/checklists/` para trackear tu avance.

---

## 🧪 Testing y Validación

### Validar tu setup

```bash
# Test completo de setup
python examples/scripts/00-test-connection.py --all

# Test individual por servidor
python examples/scripts/00-test-connection.py --server hapi-local
python examples/scripts/00-test-connection.py --server gcp
```

### Validar recursos FHIR

```bash
# Usando CLI tool (Proyecto 1)
python projects/cli-tools/fhir-cli.py validate patient.json

# Usando $validate operation
curl -X POST http://localhost:8080/fhir/Patient/$validate \
  -H "Content-Type: application/fhir+json" \
  -d @examples/payloads/patients/patient-001.json
```

---

## 📊 Versionado del Curso

Este curso sigue **Semantic Versioning** (semver):

```
MAJOR.MINOR.PATCH
```

- **MAJOR**: Cambios incompatibles (reestructuración total, cambio de FHIR version)
- **MINOR**: Nuevas funcionalidades (nuevos módulos, proyectos)
- **PATCH**: Correcciones, mejoras menores

### Historial de versiones

Ver [CHANGELOG.md](CHANGELOG.md) para detalles completos.

| Versión | Fecha | Descripción |
|---------|-------|-------------|
| 1.0.0 | 2026-01-31 | Lanzamiento inicial del curso |

### Verificar versión

```bash
cat VERSION
```

### Actualizar a nueva versión

```bash
# Desde tu branch de training
git fetch origin
git merge origin/main  # Trae updates del curso

# Revisar cambios
cat CHANGELOG.md
```

---

## 🤝 Contribuciones y Feedback

### Reportar errores o sugerencias

1. Crear issue en GitHub
2. Etiquetar apropiadamente:
   - `bug`: Error en código o documentación
   - `enhancement`: Mejora
   - `question`: Duda o clarificación

### Contribuir mejoras

1. Fork del repositorio
2. Crear branch: `feature/nueva-funcionalidad`
3. Commit cambios
4. Push y crear Pull Request

---

## 📚 Recursos Adicionales

### Documentación oficial

- [HL7 FHIR R4 Specification](http://hl7.org/fhir/R4/)
- [HAPI FHIR Documentation](https://hapifhir.io/hapi-fhir/docs/)
- [Google Cloud Healthcare API](https://cloud.google.com/healthcare-api/docs)
- [SMART on FHIR](https://docs.smarthealthit.org/)

### Comunidades

- [chat.fhir.org](https://chat.fhir.org/) - Zulip de HL7
- [StackOverflow - hl7-fhir](https://stackoverflow.com/questions/tagged/hl7-fhir)
- [FHIR DevDays](https://www.devdays.com/)

### Herramientas

- [Synthea](https://github.com/synthetichealth/synthea) - Generador de datos sintéticos
- [Inferno Testing](https://inferno-framework.github.io/) - Conformance testing
- [FHIR Shorthand](https://fshschool.org/) - Lenguaje para definir perfiles

### Implementación Guides relevantes

- [US Core](http://hl7.org/fhir/us/core/)
- [International Patient Summary (IPS)](http://hl7.org/fhir/uv/ips/)
- [DaVinci Payer Data Exchange](http://hl7.org/fhir/us/davinci-pdex/)

---

## 📄 Licencia

Este material educativo es **open source** bajo licencia MIT.

Ver [LICENSE](LICENSE) para detalles.

---

## ✉️ Contacto

**Mantenedor**: Didier Fallas  
**Email**: [contacto en GitHub profile]  
**GitHub**: [@didierfallas](https://github.com/didierfallas)

---

## 🙏 Agradecimientos

- HL7 International por FHIR
- Smile CDR por HAPI FHIR
- Google Cloud Healthcare team
- Comunidad FHIR

---

**¡Bienvenido al FHIR Mastery Workshop! 🚀**

Para comenzar, ve a [docs/modules/00-setup.md](docs/modules/00-setup.md)
