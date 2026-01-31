# Setup: Google Cloud Healthcare API

**Duración estimada**: 30 minutos  
**Costo**: ~$0-2/mes con free tier (300 USD de créditos gratis para nuevos usuarios)

---

## 📋 Objetivo

Configurar Google Cloud Healthcare API para tener un servidor FHIR R4 completamente gestionado en la nube, ideal para simular entornos de producción y laboratorios.

---

## ✅ Requisitos Previos

- [x] Cuenta de Google Cloud Platform ([Crear cuenta](https://cloud.google.com/free))
- [x] Tarjeta de crédito (para verificación, no se cobra con free tier)
- [x] `gcloud` CLI instalado ([Descargar](https://cloud.google.com/sdk/install))
- [x] Conocimientos básicos de GCP (proyectos, IAM, APIs)

---

## 🚀 Setup Paso a Paso

### Paso 1: Crear proyecto GCP

#### Opción A: Desde consola web

1. Ir a https://console.cloud.google.com
2. Click en selector de proyecto (arriba izquierda)
3. Click "New Project"
4. Nombre: `fhir-workshop`
5. Click "Create"

#### Opción B: Desde CLI

```bash
export PROJECT_ID="fhir-workshop-$(whoami)"

gcloud projects create $PROJECT_ID \
  --name="FHIR Workshop" \
  --set-as-default

gcloud config set project $PROJECT_ID
```

### Paso 2: Habilitar billing

⚠️ **Importante**: Necesario para usar Healthcare API (pero hay free tier)

1. Ir a https://console.cloud.google.com/billing
2. Link proyecto a billing account
3. Activar free trial si es primera vez

O desde CLI:

```bash
gcloud beta billing projects link $PROJECT_ID \
  --billing-account=YOUR-BILLING-ACCOUNT-ID
```

Ver billing accounts:

```bash
gcloud beta billing accounts list
```

### Paso 3: Habilitar Healthcare API

```bash
gcloud services enable healthcare.googleapis.com
```

Verificar:

```bash
gcloud services list --enabled | grep healthcare
```

Output esperado:
```
healthcare.googleapis.com         Cloud Healthcare API
```

### Paso 4: Configurar autenticación

```bash
gcloud auth application-default login
```

Esto abre navegador para autenticar y guarda credenciales en:
- Linux/macOS: `~/.config/gcloud/application_default_credentials.json`
- Windows: `%APPDATA%\gcloud\application_default_credentials.json`

Verificar:

```bash
gcloud auth application-default print-access-token
```

### Paso 5: Crear dataset

Dataset = contenedor para FHIR stores, DICOM stores, etc.

```bash
export LOCATION="us-central1"
export DATASET_ID="fhir-workshop-dataset"

gcloud healthcare datasets create $DATASET_ID \
  --location=$LOCATION
```

Verificar:

```bash
gcloud healthcare datasets list --location=$LOCATION
```

### Paso 6: Crear FHIR store

```bash
export FHIR_STORE_ID="hospital-fhir-store"

gcloud healthcare fhir-stores create $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --version=R4 \
  --enable-update-create \
  --disable-referential-integrity
```

Opciones:
- `--version=R4`: FHIR R4
- `--enable-update-create`: Permite PUT para crear recursos
- `--disable-referential-integrity`: No valida referencias (útil para desarrollo)

Verificar:

```bash
gcloud healthcare fhir-stores list \
  --dataset=$DATASET_ID \
  --location=$LOCATION
```

### Paso 7: Configurar permisos (opcional)

Si trabajas en equipo o con service accounts:

```bash
gcloud healthcare fhir-stores add-iam-policy-binding $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --member="user:tu-email@gmail.com" \
  --role="roles/healthcare.fhirResourceEditor"
```

Roles disponibles:
- `roles/healthcare.fhirResourceReader`: Solo lectura
- `roles/healthcare.fhirResourceEditor`: Lectura/escritura
- `roles/healthcare.fhirStoreAdmin`: Admin completo

---

## 🔍 Verificación

### Test 1: Capability Statement

```bash
export BASE_URL="https://healthcare.googleapis.com/v1/projects/$PROJECT_ID/locations/$LOCATION/datasets/$DATASET_ID/fhirStores/$FHIR_STORE_ID/fhir"

curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "${BASE_URL}/metadata"
```

**Resultado esperado**: JSON con `"resourceType": "CapabilityStatement"`

### Test 2: Crear Patient

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/fhir+json" \
  "${BASE_URL}/Patient" \
  -d '{
    "resourceType": "Patient",
    "identifier": [{
      "system": "http://gcp.example.org/patients",
      "value": "GCP-001"
    }],
    "name": [{
      "family": "Cloud",
      "given": ["Google"]
    }],
    "gender": "unknown",
    "birthDate": "1998-09-04"
  }'
```

**Resultado esperado**:
- HTTP 201 Created
- JSON con Patient + `id` asignado

### Test 3: Buscar Patients

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "${BASE_URL}/Patient"
```

**Resultado esperado**: Bundle con Patient creado

### Test 4: Desde Python

```python
from google.auth import default
from google.auth.transport.requests import Request
import requests

credentials, project = default()
credentials.refresh(Request())

base_url = f"https://healthcare.googleapis.com/v1/projects/{project}/locations/us-central1/datasets/fhir-workshop-dataset/fhirStores/hospital-fhir-store/fhir"

headers = {
    "Authorization": f"Bearer {credentials.token}",
    "Content-Type": "application/fhir+json"
}

response = requests.get(f"{base_url}/metadata", headers=headers)
print(response.status_code)
print(response.json()["resourceType"])
```

---

## 🔧 Configuración Avanzada

### Crear múltiples FHIR stores

Para simular diferentes entidades (hospital, clínica, lab):

```bash
gcloud healthcare fhir-stores create clinic-fhir-store \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --version=R4

gcloud healthcare fhir-stores create lab-fhir-store \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --version=R4
```

URLs:
```
Hospital: ${BASE_URL}/hospital-fhir-store/fhir
Clínica:  ${BASE_URL}/clinic-fhir-store/fhir
Lab:      ${BASE_URL}/lab-fhir-store/fhir
```

### Habilitar validación de perfiles

```bash
gcloud healthcare fhir-stores update $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --validation-config-enabled
```

### Configurar export a BigQuery

Para análisis de datos:

```bash
gcloud healthcare fhir-stores update $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --enable-streaming-export \
  --bigquery-dataset-uri="bq://$PROJECT_ID.fhir_analytics"
```

### Service Account (para CI/CD)

```bash
export SA_NAME="fhir-workshop-sa"

gcloud iam service-accounts create $SA_NAME \
  --display-name="FHIR Workshop Service Account"

gcloud healthcare fhir-stores add-iam-policy-binding $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --member="serviceAccount:$SA_NAME@$PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/healthcare.fhirResourceEditor"

gcloud iam service-accounts keys create ~/fhir-sa-key.json \
  --iam-account="$SA_NAME@$PROJECT_ID.iam.gserviceaccount.com"
```

Usar en código:

```bash
export GOOGLE_APPLICATION_CREDENTIALS=~/fhir-sa-key.json
```

---

## 💰 Costos

### Free tier

- Primeros 1 GB de almacenamiento: **GRATIS**
- Primeros 25,000 requests/mes: **GRATIS**

### Pricing después de free tier

- Almacenamiento: $0.33/GB/mes
- Requests: $0.015 por 1,000 requests

**Estimado para este curso**: < $1/mes

Ver pricing completo: https://cloud.google.com/healthcare-api/pricing

### Monitorear costos

```bash
gcloud billing budgets list
```

Configurar alerta:

```bash
gcloud billing budgets create \
  --billing-account=YOUR-BILLING-ACCOUNT-ID \
  --display-name="FHIR Workshop Budget" \
  --budget-amount=10USD
```

---

## 🐛 Troubleshooting

### Problema: "Permission denied" al crear dataset

**Causa**: Billing no habilitado o permisos insuficientes

**Solución**:

1. Verificar billing:
   ```bash
   gcloud beta billing projects describe $PROJECT_ID
   ```

2. Verificar permisos:
   ```bash
   gcloud projects get-iam-policy $PROJECT_ID \
     --flatten="bindings[].members" \
     --filter="bindings.members:user:tu-email@gmail.com"
   ```

3. Necesitas rol `roles/owner` o `roles/healthcare.datasetAdmin`

### Problema: "API not enabled"

```bash
gcloud services enable healthcare.googleapis.com
```

Esperar 1-2 minutos y reintentar.

### Problema: Token expirado

```bash
gcloud auth application-default login
```

Los tokens duran ~1 hora. Re-autenticar cuando expire.

### Problema: 401 Unauthorized desde Python

Verificar credenciales:

```python
from google.auth import default
credentials, project = default()
print(f"Project: {project}")
print(f"Credentials valid: {credentials.valid}")
```

Si `valid=False`:

```python
from google.auth.transport.requests import Request
credentials.refresh(Request())
```

### Problema: 403 Forbidden

Verificar permisos del FHIR store:

```bash
gcloud healthcare fhir-stores get-iam-policy $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION
```

Agregar permisos:

```bash
gcloud healthcare fhir-stores add-iam-policy-binding $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --member="user:tu-email@gmail.com" \
  --role="roles/healthcare.fhirResourceEditor"
```

---

## 🔄 Comandos Útiles

```bash
gcloud healthcare datasets list --location=$LOCATION

gcloud healthcare fhir-stores list \
  --dataset=$DATASET_ID \
  --location=$LOCATION

gcloud healthcare fhir-stores describe $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION

gcloud healthcare fhir-stores export gcs $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --gcs-uri-prefix="gs://your-bucket/export/"

gcloud healthcare fhir-stores delete $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION
```

---

## 🧹 Limpieza (al finalizar curso)

### Opción 1: Borrar solo FHIR stores

```bash
gcloud healthcare fhir-stores delete $FHIR_STORE_ID \
  --dataset=$DATASET_ID \
  --location=$LOCATION \
  --quiet
```

### Opción 2: Borrar dataset completo

```bash
gcloud healthcare datasets delete $DATASET_ID \
  --location=$LOCATION \
  --quiet
```

### Opción 3: Borrar proyecto completo

⚠️ **CUIDADO**: Borra TODOS los recursos del proyecto.

```bash
gcloud projects delete $PROJECT_ID --quiet
```

---

## 📝 Variables de Entorno

Agregar a tu `.env`:

```bash
GCP_PROJECT_ID=fhir-workshop-tu-nombre
GCP_REGION=us-central1
GCP_LOCATION=us-central1
GCP_DATASET_ID=fhir-workshop-dataset
GCP_FHIR_STORE_ID=hospital-fhir-store
```

O exportar en shell:

```bash
export GCP_PROJECT_ID="fhir-workshop-tu-nombre"
export GCP_LOCATION="us-central1"
export GCP_DATASET_ID="fhir-workshop-dataset"
export GCP_FHIR_STORE_ID="hospital-fhir-store"
export GCP_BASE_URL="https://healthcare.googleapis.com/v1/projects/${GCP_PROJECT_ID}/locations/${GCP_LOCATION}/datasets/${GCP_DATASET_ID}/fhirStores/${GCP_FHIR_STORE_ID}/fhir"
```

---

## ✅ Checklist de Finalización

- [ ] Proyecto GCP creado y billing habilitado
- [ ] Healthcare API habilitada
- [ ] Autenticación configurada (`gcloud auth application-default login`)
- [ ] Dataset creado
- [ ] FHIR store creado (R4)
- [ ] Capability statement funciona
- [ ] Puedo crear Patient con curl
- [ ] Puedo buscar resources
- [ ] Test desde Python exitoso
- [ ] Variables en `.env` configuradas

---

## 📚 Próximos Pasos

1. Crear script Python helper: [Ver ejemplo](../../examples/scripts/gcp-client.py)
2. Comenzar Módulo 1: [Interoperabilidad](../modules/01-interoperability.md)
3. Configurar multi-instance si necesario

---

## 📖 Referencias

- [GCP Healthcare API Documentation](https://cloud.google.com/healthcare-api/docs)
- [FHIR Store REST API Reference](https://cloud.google.com/healthcare-api/docs/reference/rest/v1/projects.locations.datasets.fhirStores)
- [Pricing Calculator](https://cloud.google.com/products/calculator)
- [Quotas and Limits](https://cloud.google.com/healthcare-api/quotas)
