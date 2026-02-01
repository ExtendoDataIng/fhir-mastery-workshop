# 📦 Ejemplos de Payloads FHIR R4

Este directorio contiene ejemplos de payloads FHIR R4 válidos que pueden ser utilizados para pruebas, desarrollo y aprendizaje.

## 📁 Estructura

```
payloads/
├── patients/              # Ejemplos de recursos Patient
├── observations/          # Ejemplos de recursos Observation
├── bundles/              # Ejemplos de Bundles
└── README.md             # Este archivo
```

---

## 👥 Pacientes (patients/)

### patient-001.json
**Descripción**: Paciente femenino de Costa Rica

**Datos**:
- **Nombre**: María García López
- **Género**: Femenino
- **Fecha de Nacimiento**: 1985-03-15
- **País**: Costa Rica
- **Identificadores**: MRN, ID Nacional
- **Estado Civil**: Casada
- **Idioma**: Español (Costa Rica)

**Características FHIR**:
- Identificadores múltiples
- Contacto de emergencia
- Información de comunicación
- Referencias a profesional y organización

**Uso**: Ejemplo de paciente completo con información demográfica detallada

---

### patient-002.json
**Descripción**: Paciente masculino de España

**Datos**:
- **Nombre**: Juan Pérez Rodríguez
- **Género**: Masculino
- **Fecha de Nacimiento**: 1978-07-22
- **País**: España
- **Identificadores**: MRN, DNI
- **Estado Civil**: Soltero
- **Idiomas**: Español (España), Inglés

**Características FHIR**:
- Múltiples idiomas de comunicación
- Información de contacto laboral
- Identificadores con sistemas específicos de país

**Uso**: Ejemplo de paciente con múltiples idiomas y contexto europeo

---

## 📊 Observaciones (observations/)

### observation-bp.json
**Descripción**: Medición de Presión Arterial

**Datos**:
- **Código LOINC**: 85354-9 (Blood pressure panel)
- **Sistólica**: 120 mmHg (Normal)
- **Diastólica**: 80 mmHg (Normal)
- **Fecha**: 2024-01-31T10:30:00Z
- **Estado**: Final

**Características FHIR**:
- Componentes múltiples (sistólica y diastólica)
- Rangos de referencia
- Interpretación de valores
- Categoría: Vital Signs

**Uso**: Ejemplo de observación con componentes y rangos de referencia

---

### observation-glucose.json
**Descripción**: Medición de Glucosa en Sangre

**Datos**:
- **Código LOINC**: 2345-7 (Glucose in Serum or Plasma)
- **Valor**: 105 mg/dL
- **Interpretación**: Normal
- **Fecha**: 2024-01-31T10:45:00Z
- **Estado**: Final
- **Notas**: Muestra en ayunas

**Características FHIR**:
- Valor cuantitativo simple
- Rango de referencia
- Notas clínicas
- Categoría: Laboratory

**Uso**: Ejemplo de observación de laboratorio con notas

---

## 📦 Bundles (bundles/)

### bundle-create-patient.json
**Descripción**: Bundle de transacción para crear paciente con encuentro y observación

**Contenido**:
1. **Patient** - Carlos Rodríguez García (nuevo paciente)
2. **Encounter** - Encuentro ambulatorio por cefalea
3. **Observation** - Frecuencia cardíaca (72 bpm)

**Características FHIR**:
- Tipo: `transaction`
- Referencias con `urn:uuid:`
- Múltiples recursos en una sola operación
- Método POST para cada entrada

**Uso**: Ejemplo de transacción atómica para crear múltiples recursos relacionados

---

## 🚀 Cómo Usar Estos Payloads

### 1. Con curl

```bash
# Crear un paciente
curl -X POST http://localhost:8080/fhir/Patient \
  -H "Content-Type: application/fhir+json" \
  -d @patients/patient-001.json

# Crear una observación
curl -X POST http://localhost:8080/fhir/Observation \
  -H "Content-Type: application/fhir+json" \
  -d @observations/observation-bp.json

# Ejecutar una transacción
curl -X POST http://localhost:8080/fhir/ \
  -H "Content-Type: application/fhir+json" \
  -d @bundles/bundle-create-patient.json
```

### 2. Con Python

```python
import json
import requests

# Cargar payload
with open('patients/patient-001.json', 'r') as f:
    patient = json.load(f)

# Enviar al servidor
response = requests.post(
    'http://localhost:8080/fhir/Patient',
    json=patient,
    headers={'Content-Type': 'application/fhir+json'}
)

print(response.json())
```

### 3. Con Postman

1. Abrir Postman
2. Crear nueva solicitud POST
3. URL: `http://localhost:8080/fhir/Patient`
4. Headers: `Content-Type: application/fhir+json`
5. Body: Copiar contenido del archivo JSON
6. Enviar

### 4. Con los Scripts de Ejemplo

```bash
# Usar los scripts Python del taller
python examples/scripts/01-create-patient.py
python examples/scripts/02-create-encounter-observations.py
python examples/scripts/04-transaction-bundle.py
```

---

## ✅ Validación

### Validar con FHIR Validator

```bash
# Validar un paciente
curl -X POST http://localhost:8080/fhir/Patient/\$validate \
  -H "Content-Type: application/fhir+json" \
  -d @patients/patient-001.json
```

### Validar Localmente

```python
from fhir.resources.patient import Patient
import json

with open('patients/patient-001.json', 'r') as f:
    data = json.load(f)

patient = Patient(**data)
print(patient.dict())  # Valida automáticamente
```

---

## 📋 Características de los Payloads

### Pacientes
- ✅ Identificadores múltiples
- ✅ Información demográfica completa
- ✅ Contactos de emergencia
- ✅ Información de comunicación
- ✅ Referencias a profesionales y organizaciones
- ✅ Metadatos FHIR

### Observaciones
- ✅ Códigos LOINC válidos
- ✅ Valores cuantitativos con unidades
- ✅ Rangos de referencia
- ✅ Interpretación de valores
- ✅ Notas clínicas
- ✅ Categorías apropiadas

### Bundles
- ✅ Tipo transaction
- ✅ Referencias con urn:uuid:
- ✅ Múltiples recursos relacionados
- ✅ Operaciones POST válidas
- ✅ Estructura correcta para transacciones atómicas

---

## 🔗 Referencias Externas

### Códigos LOINC Utilizados
- **85354-9**: Blood pressure panel with all children optional
- **8480-6**: Systolic blood pressure
- **8462-4**: Diastolic blood pressure
- **2345-7**: Glucose [Mass/volume] in Serum or Plasma
- **8867-4**: Heart rate

### Sistemas de Códigos
- **SNOMED CT**: http://snomed.info/sct
- **LOINC**: http://loinc.org
- **HL7 v3**: http://terminology.hl7.org/CodeSystem/

### Documentación
- [FHIR Patient](http://hl7.org/fhir/patient.html)
- [FHIR Observation](http://hl7.org/fhir/observation.html)
- [FHIR Bundle](http://hl7.org/fhir/bundle.html)

---

## 💡 Casos de Uso

### Desarrollo
- Pruebas unitarias
- Pruebas de integración
- Desarrollo de APIs
- Validación de esquemas

### Aprendizaje
- Entender estructura FHIR
- Aprender sobre recursos
- Practicar búsquedas
- Entender transacciones

### Demostración
- Presentaciones
- Demostraciones de producto
- Pruebas de concepto
- Documentación

---

## 🔧 Personalización

Para crear tus propios payloads:

1. **Copiar un archivo existente**
   ```bash
   cp patients/patient-001.json patients/patient-custom.json
   ```

2. **Modificar los datos**
   - Cambiar nombres, fechas, identificadores
   - Mantener la estructura FHIR
   - Usar códigos válidos

3. **Validar**
   ```bash
   curl -X POST http://localhost:8080/fhir/Patient/\$validate \
     -H "Content-Type: application/fhir+json" \
     -d @patients/patient-custom.json
   ```

---

## 📝 Notas Importantes

- Todos los payloads son **válidos FHIR R4**
- Los datos son **ficticios** para propósitos de demostración
- Los identificadores pueden necesitar **ajustarse** según tu sistema
- Las referencias pueden necesitar **actualizarse** según tus IDs reales
- Los códigos LOINC y SNOMED CT son **reales y válidos**

---

## 🆘 Solución de Problemas

### Error: "Invalid resource"
- Verificar que el JSON sea válido
- Validar contra el esquema FHIR
- Revisar los códigos utilizados

### Error: "Reference not found"
- Asegurar que los recursos referenciados existan
- Usar IDs correctos
- En bundles, usar `urn:uuid:` para referencias internas

### Error: "Invalid code"
- Verificar que los códigos LOINC/SNOMED sean válidos
- Usar sistemas de códigos correctos
- Consultar la documentación de terminología

---

## 📞 Soporte

Para más información:
- Consulta la documentación FHIR: http://hl7.org/fhir/
- Revisa los módulos educativos del taller
- Usa la tarjeta de referencia rápida
- Consulta el glosario de términos

---

**Última actualización**: 31 de Enero de 2025  
**Versión FHIR**: R4 (4.0.1)  
**Estado**: Listo para usar

