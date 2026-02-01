# 📋 Lista de Verificación de Finalización de Proyectos

## 🎯 Descripción General

Esta lista de verificación proporciona un desglose detallado de todos los pasos necesarios para completar exitosamente los tres proyectos prácticos del taller FHIR Mastery. Cada proyecto se divide en fases: Configuración, Desarrollo, Pruebas e Implementación.

---

## 📌 PROYECTO 1: Suite de Herramientas CLI

### Fase 1: Configuración del Entorno

- [ ] **1.1** Crear directorio del proyecto: `mkdir fhir-cli-tools && cd fhir-cli-tools`
- [ ] **1.2** Inicializar repositorio Git: `git init`
- [ ] **1.3** Crear estructura de directorios:
  - [ ] `src/` - Código fuente principal
  - [ ] `tests/` - Pruebas unitarias
  - [ ] `examples/` - Ejemplos de uso
  - [ ] `docs/` - Documentación
  - [ ] `config/` - Archivos de configuración
- [ ] **1.4** Crear archivo `requirements.txt` con dependencias:
  ```
  fhir.resources>=6.4.0
  requests>=2.28.0
  click>=8.1.0
  python-dotenv>=0.20.0
  rich>=13.0.0
  ```
- [ ] **1.5** Crear archivo `.env.example` con variables de entorno
- [ ] **1.6** Crear archivo `.gitignore` (excluir `.env`, `__pycache__`, `.venv`)
- [ ] **1.7** Crear `README.md` con instrucciones de instalación

### Fase 2: Desarrollo de Componentes Base

#### 2.1 Clase Base FHIRClient

- [ ] **2.1.1** Crear archivo `src/fhir_client.py`
- [ ] **2.1.2** Implementar clase `FHIRClient` con:
  - [ ] Constructor que acepte URL base y credenciales
  - [ ] Método `connect()` para validar conexión
  - [ ] Método `create_resource()` para crear recursos
  - [ ] Método `read_resource()` para leer recursos
  - [ ] Método `update_resource()` para actualizar recursos
  - [ ] Método `delete_resource()` para eliminar recursos
  - [ ] Método `search()` para búsquedas
  - [ ] Manejo de errores y excepciones
  - [ ] Logging de operaciones
- [ ] **2.1.3** Implementar autenticación (Basic Auth, OAuth2)
- [ ] **2.1.4** Implementar reintentos automáticos
- [ ] **2.1.5** Crear pruebas unitarias para FHIRClient

#### 2.2 Transformador CSV

- [ ] **2.2.1** Crear archivo `src/csv_transformer.py`
- [ ] **2.2.2** Implementar clase `CSVTransformer` con:
  - [ ] Método `read_csv()` para leer archivos CSV
  - [ ] Método `validate_data()` para validar datos
  - [ ] Método `transform_to_patient()` para convertir a Patient
  - [ ] Método `transform_to_observation()` para convertir a Observation
  - [ ] Método `transform_to_encounter()` para convertir a Encounter
  - [ ] Manejo de errores de validación
  - [ ] Generación de reportes de errores
- [ ] **2.2.3** Crear mapeo de columnas CSV a campos FHIR
- [ ] **2.2.4** Implementar validación de tipos de datos
- [ ] **2.2.5** Crear pruebas unitarias para CSVTransformer

### Fase 3: Desarrollo de Comandos CLI

#### 3.1 Comando: Crear Paciente

- [ ] **3.1.1** Crear archivo `src/commands/create_patient.py`
- [ ] **3.1.2** Implementar comando Click con:
  - [ ] Parámetro `--name` (nombre del paciente)
  - [ ] Parámetro `--dob` (fecha de nacimiento)
  - [ ] Parámetro `--gender` (género)
  - [ ] Parámetro `--mrn` (número de historia clínica)
  - [ ] Parámetro `--phone` (teléfono)
  - [ ] Parámetro `--email` (correo electrónico)
  - [ ] Opción `--server` (URL del servidor FHIR)
- [ ] **3.1.3** Validar entrada del usuario
- [ ] **3.1.4** Crear recurso Patient en el servidor
- [ ] **3.1.5** Mostrar resultado con Rich (tabla formateada)
- [ ] **3.1.6** Guardar ID del paciente creado

#### 3.2 Comando: Buscar Pacientes

- [ ] **3.2.1** Crear archivo `src/commands/search_patients.py`
- [ ] **3.2.2** Implementar comando Click con:
  - [ ] Parámetro `--name` (buscar por nombre)
  - [ ] Parámetro `--mrn` (buscar por MRN)
  - [ ] Parámetro `--dob` (buscar por fecha de nacimiento)
  - [ ] Opción `--limit` (número máximo de resultados)
  - [ ] Opción `--offset` (paginación)
- [ ] **3.2.3** Ejecutar búsqueda en servidor FHIR
- [ ] **3.2.4** Mostrar resultados en tabla formateada
- [ ] **3.2.5** Implementar paginación

#### 3.3 Comando: Validar Recursos

- [ ] **3.3.1** Crear archivo `src/commands/validate_resource.py`
- [ ] **3.3.2** Implementar comando Click con:
  - [ ] Parámetro `--file` (archivo JSON a validar)
  - [ ] Parámetro `--resource-type` (tipo de recurso)
  - [ ] Opción `--profile` (perfil FHIR específico)
- [ ] **3.3.3** Cargar y parsear JSON
- [ ] **3.3.4** Validar contra esquema FHIR
- [ ] **3.3.5** Mostrar errores y advertencias
- [ ] **3.3.6** Generar reporte de validación

#### 3.4 Comando: Cargar Datos Masivos

- [ ] **3.4.1** Crear archivo `src/commands/bulk_load.py`
- [ ] **3.4.2** Implementar comando Click con:
  - [ ] Parámetro `--file` (archivo CSV)
  - [ ] Parámetro `--resource-type` (tipo de recurso)
  - [ ] Opción `--batch-size` (tamaño de lote)
  - [ ] Opción `--dry-run` (simular sin crear)
- [ ] **3.4.3** Leer archivo CSV
- [ ] **3.4.4** Transformar datos a recursos FHIR
- [ ] **3.4.5** Crear recursos en lotes
- [ ] **3.4.6** Mostrar progreso con barra de progreso
- [ ] **3.4.7** Generar reporte de carga

#### 3.5 Comando: Exportar Datos

- [ ] **3.5.1** Crear archivo `src/commands/export_data.py`
- [ ] **3.5.2** Implementar comando Click con:
  - [ ] Parámetro `--resource-type` (tipo de recurso)
  - [ ] Parámetro `--output` (archivo de salida)
  - [ ] Opción `--format` (JSON o CSV)
  - [ ] Opción `--query` (parámetros de búsqueda)
- [ ] **3.5.3** Buscar recursos en servidor
- [ ] **3.5.4** Exportar a JSON o CSV
- [ ] **3.5.5** Guardar archivo
- [ ] **3.5.6** Mostrar estadísticas de exportación

### Fase 4: Integración CLI Principal

- [ ] **4.1** Crear archivo `src/cli.py` con grupo principal Click
- [ ] **4.2** Registrar todos los comandos
- [ ] **4.3** Implementar comando `--version`
- [ ] **4.4** Implementar comando `--help`
- [ ] **4.5** Crear punto de entrada en `setup.py` o `pyproject.toml`
- [ ] **4.6** Probar instalación: `pip install -e .`
- [ ] **4.7** Probar ejecución: `fhir-cli --help`

### Fase 5: Pruebas

- [ ] **5.1** Crear archivo `tests/test_fhir_client.py`
- [ ] **5.2** Crear archivo `tests/test_csv_transformer.py`
- [ ] **5.3** Crear archivo `tests/test_commands.py`
- [ ] **5.4** Escribir pruebas unitarias para cada componente
- [ ] **5.5** Escribir pruebas de integración
- [ ] **5.6** Ejecutar pruebas: `pytest tests/`
- [ ] **5.7** Verificar cobertura: `pytest --cov=src tests/`
- [ ] **5.8** Objetivo: Cobertura ≥ 80%

### Fase 6: Documentación

- [ ] **6.1** Crear `docs/INSTALLATION.md` - Guía de instalación
- [ ] **6.2** Crear `docs/USAGE.md` - Guía de uso de comandos
- [ ] **6.3** Crear `docs/API.md` - Documentación de API
- [ ] **6.4** Crear `docs/EXAMPLES.md` - Ejemplos prácticos
- [ ] **6.5** Crear ejemplos en `examples/` directorio
- [ ] **6.6** Documentar cada comando con ejemplos

### Fase 7: Validación Final

- [ ] **7.1** Ejecutar todos los comandos manualmente
- [ ] **7.2** Probar con servidor FHIR real (HAPI)
- [ ] **7.3** Verificar manejo de errores
- [ ] **7.4** Verificar mensajes de usuario
- [ ] **7.5** Ejecutar linter: `pylint src/`
- [ ] **7.6** Ejecutar formateador: `black src/`
- [ ] **7.7** Ejecutar verificador de tipos: `mypy src/`
- [ ] **7.8** Crear commit final: `git commit -m "feat: complete CLI tools suite"`

---

## 📌 PROYECTO 2: API REST + Pipeline de Ingesta

### Fase 1: Configuración del Entorno

- [ ] **1.1** Crear directorio del proyecto: `mkdir fhir-api-pipeline && cd fhir-api-pipeline`
- [ ] **1.2** Inicializar repositorio Git: `git init`
- [ ] **1.3** Crear estructura de directorios:
  - [ ] `app/` - Código de la aplicación
  - [ ] `app/api/` - Rutas API
  - [ ] `app/models/` - Modelos de datos
  - [ ] `app/services/` - Servicios de negocio
  - [ ] `app/pipelines/` - Pipelines ETL
  - [ ] `tests/` - Pruebas
  - [ ] `docker/` - Archivos Docker
  - [ ] `docs/` - Documentación
- [ ] **1.4** Crear archivo `requirements.txt`:
  ```
  fastapi>=0.95.0
  uvicorn>=0.21.0
  fhir.resources>=6.4.0
  requests>=2.28.0
  sqlalchemy>=2.0.0
  pydantic>=1.10.0
  python-dotenv>=0.20.0
  ```
- [ ] **1.5** Crear archivo `.env.example`
- [ ] **1.6** Crear archivo `.gitignore`
- [ ] **1.7** Crear `docker-compose.yml` con HAPI FHIR

### Fase 2: Configuración de Docker

- [ ] **2.1** Crear `docker/Dockerfile` para aplicación FastAPI
- [ ] **2.2** Crear `docker-compose.yml` con:
  - [ ] Servicio HAPI FHIR (puerto 8080)
  - [ ] Servicio FastAPI (puerto 8000)
  - [ ] Servicio PostgreSQL (puerto 5432)
  - [ ] Volúmenes persistentes
  - [ ] Variables de entorno
- [ ] **2.3** Crear `docker/.env` con configuración
- [ ] **2.4** Probar: `docker-compose up`
- [ ] **2.5** Verificar servicios accesibles

### Fase 3: Desarrollo de API REST

#### 3.1 Configuración de FastAPI

- [ ] **3.1.1** Crear archivo `app/main.py`
- [ ] **3.1.2** Inicializar aplicación FastAPI
- [ ] **3.1.3** Configurar CORS
- [ ] **3.1.4** Configurar logging
- [ ] **3.1.5** Crear middleware de autenticación
- [ ] **3.1.6** Crear manejador de excepciones global

#### 3.2 Modelos Pydantic

- [ ] **3.2.1** Crear archivo `app/models/patient.py`
- [ ] **3.2.2** Crear archivo `app/models/encounter.py`
- [ ] **3.2.3** Crear archivo `app/models/observation.py`
- [ ] **3.2.4** Definir esquemas Pydantic para cada recurso
- [ ] **3.2.5** Implementar validación de datos

#### 3.3 Rutas API - Pacientes

- [ ] **3.3.1** Crear archivo `app/api/patients.py`
- [ ] **3.3.2** Implementar ruta `POST /patients` - Crear paciente
- [ ] **3.3.3** Implementar ruta `GET /patients/{id}` - Obtener paciente
- [ ] **3.3.4** Implementar ruta `GET /patients` - Listar pacientes
- [ ] **3.3.5** Implementar ruta `PUT /patients/{id}` - Actualizar paciente
- [ ] **3.3.6** Implementar ruta `DELETE /patients/{id}` - Eliminar paciente
- [ ] **3.3.7** Implementar búsqueda con parámetros
- [ ] **3.3.8** Implementar paginación

#### 3.4 Rutas API - Encuentros

- [ ] **3.4.1** Crear archivo `app/api/encounters.py`
- [ ] **3.4.2** Implementar CRUD completo para Encounter
- [ ] **3.4.3** Implementar búsqueda por paciente
- [ ] **3.4.4** Implementar búsqueda por fecha

#### 3.5 Rutas API - Observaciones

- [ ] **3.5.1** Crear archivo `app/api/observations.py`
- [ ] **3.5.2** Implementar CRUD completo para Observation
- [ ] **3.5.3** Implementar búsqueda por paciente
- [ ] **3.5.4** Implementar búsqueda por código LOINC

#### 3.6 Rutas API - Salud

- [ ] **3.6.1** Crear archivo `app/api/health.py`
- [ ] **3.6.2** Implementar ruta `GET /health` - Estado de la aplicación
- [ ] **3.6.3** Implementar ruta `GET /health/db` - Estado de base de datos
- [ ] **3.6.4** Implementar ruta `GET /health/fhir` - Estado del servidor FHIR

### Fase 4: Servicios de Negocio

- [ ] **4.1** Crear archivo `app/services/fhir_service.py`
- [ ] **4.2** Implementar clase `FHIRService` con:
  - [ ] Método `create_patient()`
  - [ ] Método `get_patient()`
  - [ ] Método `search_patients()`
  - [ ] Método `update_patient()`
  - [ ] Método `delete_patient()`
- [ ] **4.3** Crear archivo `app/services/validation_service.py`
- [ ] **4.4** Implementar validación de recursos FHIR
- [ ] **4.5** Crear archivo `app/services/search_service.py`
- [ ] **4.6** Implementar búsquedas avanzadas

### Fase 5: Pipeline ETL

#### 5.1 Extracción

- [ ] **5.1.1** Crear archivo `app/pipelines/extract.py`
- [ ] **5.1.2** Implementar extracción desde CSV
- [ ] **5.1.3** Implementar extracción desde JSON
- [ ] **5.1.4** Implementar extracción desde base de datos
- [ ] **5.1.5** Implementar manejo de errores

#### 5.2 Transformación

- [ ] **5.2.1** Crear archivo `app/pipelines/transform.py`
- [ ] **5.2.2** Implementar transformación a Patient
- [ ] **5.2.3** Implementar transformación a Encounter
- [ ] **5.2.4** Implementar transformación a Observation
- [ ] **5.2.5** Implementar validación durante transformación

#### 5.3 Carga

- [ ] **5.3.1** Crear archivo `app/pipelines/load.py`
- [ ] **5.3.2** Implementar carga a servidor FHIR
- [ ] **5.3.3** Implementar carga en lotes
- [ ] **5.3.4** Implementar reintentos
- [ ] **5.3.5** Implementar logging de carga

#### 5.4 Orquestación

- [ ] **5.4.1** Crear archivo `app/pipelines/orchestrator.py`
- [ ] **5.4.2** Implementar clase `ETLOrchestrator`
- [ ] **5.4.3** Implementar método `run_pipeline()`
- [ ] **5.4.4** Implementar monitoreo de progreso
- [ ] **5.4.5** Implementar manejo de errores

### Fase 6: Rutas API - Pipeline

- [ ] **6.1** Crear archivo `app/api/pipeline.py`
- [ ] **6.2** Implementar ruta `POST /pipeline/run` - Ejecutar pipeline
- [ ] **6.3** Implementar ruta `GET /pipeline/status/{job_id}` - Estado del trabajo
- [ ] **6.4** Implementar ruta `GET /pipeline/results/{job_id}` - Resultados
- [ ] **6.5** Implementar ruta `POST /pipeline/validate` - Validar datos

### Fase 7: Pruebas

- [ ] **7.1** Crear archivo `tests/test_api.py`
- [ ] **7.2** Crear archivo `tests/test_services.py`
- [ ] **7.3** Crear archivo `tests/test_pipeline.py`
- [ ] **7.4** Escribir pruebas unitarias
- [ ] **7.5** Escribir pruebas de integración
- [ ] **7.6** Ejecutar pruebas: `pytest tests/`
- [ ] **7.7** Verificar cobertura ≥ 80%

### Fase 8: Documentación

- [ ] **8.1** Crear `docs/API.md` - Documentación de endpoints
- [ ] **8.2** Crear `docs/PIPELINE.md` - Documentación del pipeline
- [ ] **8.3** Crear `docs/DEPLOYMENT.md` - Guía de despliegue
- [ ] **8.4** Crear `docs/EXAMPLES.md` - Ejemplos de uso
- [ ] **8.5** Generar documentación OpenAPI: `/docs`

### Fase 9: Validación Final

- [ ] **9.1** Ejecutar `docker-compose up`
- [ ] **9.2** Probar todos los endpoints con Postman/curl
- [ ] **9.3** Probar pipeline ETL completo
- [ ] **9.4** Verificar logs
- [ ] **9.5** Ejecutar linter y formateador
- [ ] **9.6** Ejecutar verificador de tipos
- [ ] **9.7** Crear commit final

---

## 📌 PROYECTO 3: Aplicación Web Clínica

### Fase 1: Configuración del Entorno

- [ ] **1.1** Crear proyecto Vite: `npm create vite@latest fhir-web-app -- --template react`
- [ ] **1.2** Navegar al directorio: `cd fhir-web-app`
- [ ] **1.3** Instalar dependencias: `npm install`
- [ ] **1.4** Instalar dependencias adicionales:
  ```bash
  npm install axios react-router-dom recharts tailwindcss
  npm install -D tailwindcss postcss autoprefixer
  ```
- [ ] **1.5** Inicializar Tailwind: `npx tailwindcss init -p`
- [ ] **1.6** Crear estructura de directorios:
  - [ ] `src/components/` - Componentes React
  - [ ] `src/hooks/` - Custom hooks
  - [ ] `src/pages/` - Páginas
  - [ ] `src/services/` - Servicios API
  - [ ] `src/utils/` - Utilidades
  - [ ] `src/styles/` - Estilos CSS
- [ ] **1.7** Crear archivo `.env.example`
- [ ] **1.8** Inicializar Git: `git init`

### Fase 2: Configuración de React

- [ ] **2.1** Crear archivo `src/App.jsx`
- [ ] **2.2** Configurar React Router
- [ ] **2.3** Crear layout principal
- [ ] **2.4** Configurar Tailwind CSS
- [ ] **2.5** Crear archivo `src/index.css` con estilos globales

### Fase 3: Custom Hook - useFHIR

- [ ] **3.1** Crear archivo `src/hooks/useFHIR.js`
- [ ] **3.2** Implementar hook con:
  - [ ] Estado para datos
  - [ ] Estado para carga
  - [ ] Estado para errores
  - [ ] Función `fetchPatients()`
  - [ ] Función `fetchEncounters()`
  - [ ] Función `fetchObservations()`
  - [ ] Función `createPatient()`
  - [ ] Función `updatePatient()`
  - [ ] Función `deletePatient()`
- [ ] **3.3** Implementar manejo de errores
- [ ] **3.4** Implementar caché de datos

### Fase 4: Servicios API

- [ ] **4.1** Crear archivo `src/services/api.js`
- [ ] **4.2** Configurar cliente Axios
- [ ] **4.3** Implementar funciones para:
  - [ ] Obtener pacientes
  - [ ] Crear paciente
  - [ ] Actualizar paciente
  - [ ] Eliminar paciente
  - [ ] Obtener encuentros
  - [ ] Obtener observaciones
- [ ] **4.4** Implementar manejo de errores
- [ ] **4.5** Implementar interceptores

### Fase 5: Componentes - Pacientes

#### 5.1 Componente: Lista de Pacientes

- [ ] **5.1.1** Crear archivo `src/components/PatientList.jsx`
- [ ] **5.1.2** Implementar tabla de pacientes
- [ ] **5.1.3** Implementar búsqueda
- [ ] **5.1.4** Implementar paginación
- [ ] **5.1.5** Implementar ordenamiento
- [ ] **5.1.6** Implementar acciones (ver, editar, eliminar)

#### 5.2 Componente: Detalle de Paciente

- [ ] **5.2.1** Crear archivo `src/components/PatientDetail.jsx`
- [ ] **5.2.2** Mostrar información del paciente
- [ ] **5.2.3** Mostrar encuentros del paciente
- [ ] **5.2.4** Mostrar observaciones del paciente
- [ ] **5.2.5** Implementar botón de edición

#### 5.3 Componente: Formulario de Paciente

- [ ] **5.3.1** Crear archivo `src/components/PatientForm.jsx`
- [ ] **5.3.2** Implementar campos:
  - [ ] Nombre
  - [ ] Fecha de nacimiento
  - [ ] Género
  - [ ] Teléfono
  - [ ] Correo electrónico
  - [ ] Dirección
- [ ] **5.3.3** Implementar validación
- [ ] **5.3.4** Implementar envío de formulario
- [ ] **5.3.5** Mostrar mensajes de éxito/error

### Fase 6: Componentes - Encuentros

- [ ] **6.1** Crear archivo `src/components/EncounterList.jsx`
- [ ] **6.2** Crear archivo `src/components/EncounterDetail.jsx`
- [ ] **6.3** Crear archivo `src/components/EncounterForm.jsx`
- [ ] **6.4** Implementar CRUD de encuentros

### Fase 7: Componentes - Observaciones

- [ ] **7.1** Crear archivo `src/components/ObservationList.jsx`
- [ ] **7.2** Crear archivo `src/components/ObservationChart.jsx`
- [ ] **7.3** Implementar gráficos con Recharts
- [ ] **7.4** Mostrar tendencias de observaciones

### Fase 8: Componentes - Visualización

#### 8.1 Gráficos

- [ ] **8.1.1** Crear archivo `src/components/VitalsChart.jsx`
- [ ] **8.1.2** Implementar gráfico de signos vitales
- [ ] **8.1.3** Crear archivo `src/components/LabResultsChart.jsx`
- [ ] **8.1.4** Implementar gráfico de resultados de laboratorio

#### 8.2 Dashboard

- [ ] **8.2.1** Crear archivo `src/components/Dashboard.jsx`
- [ ] **8.2.2** Mostrar estadísticas generales
- [ ] **8.2.3** Mostrar pacientes recientes
- [ ] **8.2.4** Mostrar encuentros próximos
- [ ] **8.2.5** Mostrar alertas

### Fase 9: Componentes - Utilidad

- [ ] **9.1** Crear archivo `src/components/Header.jsx`
- [ ] **9.2** Crear archivo `src/components/Sidebar.jsx`
- [ ] **9.3** Crear archivo `src/components/Footer.jsx`
- [ ] **9.4** Crear archivo `src/components/LoadingSpinner.jsx`
- [ ] **9.5** Crear archivo `src/components/ErrorAlert.jsx`
- [ ] **9.6** Crear archivo `src/components/SuccessAlert.jsx`

### Fase 10: Páginas

- [ ] **10.1** Crear archivo `src/pages/HomePage.jsx`
- [ ] **10.2** Crear archivo `src/pages/PatientsPage.jsx`
- [ ] **10.3** Crear archivo `src/pages/PatientDetailPage.jsx`
- [ ] **10.4** Crear archivo `src/pages/EncountersPage.jsx`
- [ ] **10.5** Crear archivo `src/pages/ObservationsPage.jsx`
- [ ] **10.6** Crear archivo `src/pages/NotFoundPage.jsx`

### Fase 11: Enrutamiento

- [ ] **11.1** Configurar rutas en `src/App.jsx`:
  - [ ] `/` - Página de inicio
  - [ ] `/patients` - Lista de pacientes
  - [ ] `/patients/:id` - Detalle de paciente
  - [ ] `/patients/new` - Crear paciente
  - [ ] `/encounters` - Lista de encuentros
  - [ ] `/observations` - Lista de observaciones
  - [ ] `*` - Página no encontrada
- [ ] **11.2** Implementar navegación
- [ ] **11.3** Implementar protección de rutas (si es necesario)

### Fase 12: Estilos

- [ ] **12.1** Configurar Tailwind CSS
- [ ] **12.2** Crear estilos globales
- [ ] **12.3** Crear componentes de UI reutilizables
- [ ] **12.4** Implementar tema (colores, tipografía)
- [ ] **12.5** Implementar responsive design

### Fase 13: Pruebas

- [ ] **13.1** Instalar dependencias de prueba: `npm install -D vitest @testing-library/react`
- [ ] **13.2** Crear archivo `src/components/__tests__/PatientList.test.jsx`
- [ ] **13.3** Crear archivo `src/hooks/__tests__/useFHIR.test.js`
- [ ] **13.4** Escribir pruebas unitarias
- [ ] **13.5** Escribir pruebas de integración
- [ ] **13.6** Ejecutar pruebas: `npm run test`
- [ ] **13.7** Verificar cobertura

### Fase 14: Construcción y Optimización

- [ ] **14.1** Optimizar imágenes
- [ ] **14.2** Implementar code splitting
- [ ] **14.3** Implementar lazy loading
- [ ] **14.4** Ejecutar build: `npm run build`
- [ ] **14.5** Analizar bundle: `npm run build -- --analyze`
- [ ] **14.6** Verificar tamaño de bundle

### Fase 15: Documentación

- [ ] **15.1** Crear `README.md`
- [ ] **15.2** Crear `docs/INSTALLATION.md`
- [ ] **15.3** Crear `docs/USAGE.md`
- [ ] **15.4** Crear `docs/COMPONENTS.md`
- [ ] **15.5** Crear `docs/DEPLOYMENT.md`

### Fase 16: Validación Final

- [ ] **16.1** Ejecutar `npm run dev`
- [ ] **16.2** Probar todas las páginas
- [ ] **16.3** Probar en diferentes navegadores
- [ ] **16.4** Probar en dispositivos móviles
- [ ] **16.5** Verificar accesibilidad
- [ ] **16.6** Ejecutar linter: `npm run lint`
- [ ] **16.7** Crear commit final

---

## 🔗 INTEGRACIÓN DE LOS 3 PROYECTOS

### Fase 1: Conectar CLI con API

- [ ] **1.1** Configurar CLI para usar API en lugar de servidor FHIR directo
- [ ] **1.2** Actualizar `FHIRClient` para apuntar a API
- [ ] **1.3** Probar comandos CLI contra API
- [ ] **1.4** Documentar integración

### Fase 2: Conectar Web App con API

- [ ] **2.1** Configurar URL base de API en `.env`
- [ ] **2.2** Probar todos los endpoints desde web app
- [ ] **2.3** Verificar autenticación
- [ ] **2.4** Documentar integración

### Fase 3: Flujo Completo

- [ ] **3.1** Crear paciente desde CLI
- [ ] **3.2** Verificar en API
- [ ] **3.3** Verificar en Web App
- [ ] **3.4** Actualizar desde Web App
- [ ] **3.5** Verificar en CLI
- [ ] **3.6** Documentar flujo

### Fase 4: Despliegue Integrado

- [ ] **4.1** Crear `docker-compose.yml` que incluya los 3 servicios
- [ ] **4.2** Configurar variables de entorno
- [ ] **4.3** Probar despliegue completo
- [ ] **4.4** Documentar despliegue

---

## 🧪 PRUEBAS DE ACEPTACIÓN

### Escenario 1: Crear Paciente

- [ ] **1.1** Crear paciente desde CLI
- [ ] **1.2** Verificar en API (GET /patients/{id})
- [ ] **1.3** Verificar en Web App (lista de pacientes)
- [ ] **1.4** Verificar en servidor FHIR

### Escenario 2: Crear Encuentro

- [ ] **2.1** Crear encuentro desde Web App
- [ ] **2.2** Verificar en API
- [ ] **2.3** Verificar en CLI
- [ ] **2.4** Verificar en servidor FHIR

### Escenario 3: Cargar Datos Masivos

- [ ] **3.1** Preparar archivo CSV
- [ ] **3.2** Cargar desde CLI
- [ ] **3.3** Verificar en API
- [ ] **3.4** Verificar en Web App
- [ ] **3.5** Verificar en servidor FHIR

### Escenario 4: Búsqueda Avanzada

- [ ] **4.1** Buscar desde CLI
- [ ] **4.2** Buscar desde API
- [ ] **4.3** Buscar desde Web App
- [ ] **4.4** Verificar resultados consistentes

### Escenario 5: Validación de Datos

- [ ] **5.1** Validar desde CLI
- [ ] **5.2** Validar desde API
- [ ] **5.3** Validar desde Web App
- [ ] **5.4** Verificar mensajes de error

---

## 📊 MÉTRICAS DE ÉXITO

### Código

- [ ] Cobertura de pruebas ≥ 80%
- [ ] Linter sin errores
- [ ] Formateador sin cambios
- [ ] Verificador de tipos sin errores

### Funcionalidad

- [ ] Todos los CRUD funcionan
- [ ] Búsquedas funcionan correctamente
- [ ] Validación funciona
- [ ] Manejo de errores robusto

### Rendimiento

- [ ] API responde en < 500ms
- [ ] Web App carga en < 3s
- [ ] CLI ejecuta en < 5s

### Documentación

- [ ] README completo
- [ ] Ejemplos funcionales
- [ ] Guías de instalación claras
- [ ] Guías de uso claras

---

## 🎓 RECURSOS ADICIONALES

- **Documentación FHIR**: http://hl7.org/fhir/
- **HAPI FHIR**: https://hapifhir.io/
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/
- **Tailwind CSS**: https://tailwindcss.com/

---

## ✅ FIRMA DE FINALIZACIÓN

Cuando hayas completado todos los pasos:

- [ ] Revisar esta lista completa
- [ ] Verificar que todos los checkboxes estén marcados
- [ ] Crear commit final: `git commit -m "docs: complete all projects"`
- [ ] Crear tag: `git tag -a v1.0.0 -m "FHIR Mastery Workshop Complete"`
- [ ] Documentar lecciones aprendidas
- [ ] Compartir resultados

**Fecha de Inicio**: _______________

**Fecha de Finalización**: _______________

**Notas Finales**: _______________________________________________________________

