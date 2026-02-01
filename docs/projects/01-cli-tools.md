# 🛠️ Proyecto 1: CLI Tools Suite

**Duración:** 4 horas  
**Nivel:** Intermedio  
**Objetivo:** Construir una suite de herramientas CLI para operaciones FHIR

---

## 📋 Descripción del Proyecto

Desarrollarás una suite completa de herramientas de línea de comandos para interactuar con servidores FHIR. Incluye operaciones de creación, búsqueda, validación, carga masiva y exportación de datos.

### Competencias que Desarrollarás

- ✅ Diseño de CLI con Click
- ✅ Arquitectura modular en Python
- ✅ Transformación de datos (CSV → FHIR)
- ✅ Operaciones batch
- ✅ Manejo de errores robusto
- ✅ Logging y auditoría

---

## 🏗️ Arquitectura del Proyecto

```
fhir-cli/
├── fhir_cli/
│   ├── __init__.py
│   ├── main.py                 # Punto de entrada principal
│   ├── client.py               # Cliente FHIR reutilizable
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── create.py           # Crear recursos
│   │   ├── search.py           # Buscar recursos
│   │   ├── validate.py         # Validar recursos
│   │   ├── bulk_load.py        # Carga masiva desde CSV
│   │   └── export.py           # Exportar a CSV/JSON
│   ├── transformers/
│   │   ├── __init__.py
│   │   ├── csv_transformer.py  # CSV → FHIR
│   │   └── json_transformer.py # JSON → FHIR
│   └── utils/
│       ├── __init__.py
│       ├── logger.py           # Logging
│       └── validators.py       # Validadores
├── tests/
│   ├── __init__.py
│   ├── test_client.py
│   ├── test_commands.py
│   └── test_transformers.py
├── examples/
│   ├── patients.csv
│   ├── observations.csv
│   └── sample_config.env
├── requirements.txt
├── setup.py
└── README.md
```

---

## 🎯 Características Principales

### 1. Comando CREATE
Crear recursos FHIR individuales

```bash
fhir-cli create patient --name "Juan García" --gender male --birthdate 1980-05-15
fhir-cli create observation --patient-id patient-001 --code 2345-7 --value 95
```

### 2. Comando SEARCH
Buscar recursos con filtros

```bash
fhir-cli search patient --name García --gender male
fhir-cli search observation --code 2345-7 --patient-id patient-001
```

### 3. Comando VALIDATE
Validar recursos contra FHIR spec

```bash
fhir-cli validate patient --file patient.json
fhir-cli validate observation --file observation.json
```

### 4. Comando BULK-LOAD
Cargar datos masivos desde CSV

```bash
fhir-cli bulk-load patients --file patients.csv
fhir-cli bulk-load observations --file observations.csv
```

### 5. Comando EXPORT
Exportar datos a CSV/JSON

```bash
fhir-cli export patients --format csv --output patients.csv
fhir-cli export observations --format json --output observations.json
```

---

## 💻 Implementación Completa

### 1. Cliente FHIR Base (client.py)

```python
#!/usr/bin/env python3
"""
Cliente FHIR reutilizable para operaciones comunes.
"""

import os
from typing import Dict, Optional, List
import requests
from dotenv import load_dotenv

load_dotenv()


class FHIRClient:
    """Cliente para interactuar con servidores FHIR."""

    def __init__(self, server_url: Optional[str] = None):
        """
        Inicializar cliente FHIR.

        Args:
            server_url: URL del servidor FHIR
        """
        self.server_url = server_url or os.getenv(
            "FHIR_SERVER", "http://localhost:8080/fhir"
        )
        self.headers = {"Content-Type": "application/fhir+json"}

    def create(self, resource_type: str, resource_data: Dict) -> Optional[Dict]:
        """Crear un recurso."""
        url = f"{self.server_url}/{resource_type}"
        try:
            response = requests.post(url, json=resource_data, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error creating {resource_type}: {str(e)}")

    def read(self, resource_type: str, resource_id: str) -> Optional[Dict]:
        """Leer un recurso."""
        url = f"{self.server_url}/{resource_type}/{resource_id}"
        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error reading {resource_type}/{resource_id}: {str(e)}")

    def update(self, resource_type: str, resource_id: str, resource_data: Dict) -> Optional[Dict]:
        """Actualizar un recurso."""
        url = f"{self.server_url}/{resource_type}/{resource_id}"
        try:
            response = requests.put(url, json=resource_data, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error updating {resource_type}/{resource_id}: {str(e)}")

    def delete(self, resource_type: str, resource_id: str) -> bool:
        """Eliminar un recurso."""
        url = f"{self.server_url}/{resource_type}/{resource_id}"
        try:
            response = requests.delete(url, headers=self.headers)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error deleting {resource_type}/{resource_id}: {str(e)}")

    def search(self, resource_type: str, params: Dict) -> Dict:
        """Buscar recursos."""
        url = f"{self.server_url}/{resource_type}"
        try:
            response = requests.get(url, params=params, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error searching {resource_type}: {str(e)}")

    def validate(self, resource_type: str, resource_data: Dict) -> Dict:
        """Validar un recurso."""
        url = f"{self.server_url}/{resource_type}/$validate"
        try:
            response = requests.post(url, json=resource_data, headers=self.headers)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Error validating {resource_type}: {str(e)}")
```

### 2. Transformador CSV (transformers/csv_transformer.py)

```python
#!/usr/bin/env python3
"""
Transformador de CSV a recursos FHIR.
"""

import csv
from typing import List, Dict
from datetime import datetime


class CSVTransformer:
    """Transforma datos CSV a recursos FHIR."""

    @staticmethod
    def csv_to_patients(csv_file: str) -> List[Dict]:
        """
        Convertir CSV de pacientes a recursos Patient FHIR.

        CSV esperado:
        family_name,given_name,gender,birthdate,mrn
        García,Juan,male,1980-05-15,MRN123456
        """
        patients = []

        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                patient = {
                    "resourceType": "Patient",
                    "identifier": [
                        {
                            "system": "http://hospital.example.com/mrn",
                            "value": row["mrn"],
                        }
                    ],
                    "name": [
                        {
                            "use": "official",
                            "family": row["family_name"],
                            "given": [row["given_name"]],
                        }
                    ],
                    "gender": row["gender"],
                    "birthDate": row["birthdate"],
                }
                patients.append(patient)

        return patients

    @staticmethod
    def csv_to_observations(csv_file: str, patient_id: str) -> List[Dict]:
        """
        Convertir CSV de observaciones a recursos Observation FHIR.

        CSV esperado:
        code,value,unit,status
        2345-7,95,mg/dL,final
        """
        observations = []

        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                observation = {
                    "resourceType": "Observation",
                    "status": row.get("status", "final"),
                    "code": {
                        "coding": [
                            {
                                "system": "http://loinc.org",
                                "code": row["code"],
                            }
                        ]
                    },
                    "subject": {"reference": f"Patient/{patient_id}"},
                    "effectiveDateTime": datetime.now().isoformat() + "Z",
                    "valueQuantity": {
                        "value": float(row["value"]),
                        "unit": row["unit"],
                        "system": "http://unitsofmeasure.org",
                    },
                }
                observations.append(observation)

        return observations
```

### 3. Comando Principal (main.py)

```python
#!/usr/bin/env python3
"""
CLI principal para FHIR operations.
"""

import click
from fhir_cli.client import FHIRClient
from fhir_cli.transformers.csv_transformer import CSVTransformer
from fhir_cli.utils.logger import setup_logger
import json

logger = setup_logger(__name__)


@click.group()
@click.option("--server", default=None, help="FHIR server URL")
@click.pass_context
def cli(ctx, server):
    """FHIR CLI Tools Suite."""
    ctx.ensure_object(dict)
    ctx.obj["client"] = FHIRClient(server)


@cli.command()
@click.option("--name", required=True, help="Patient name")
@click.option("--gender", required=True, help="Gender (male, female, other)")
@click.option("--birthdate", required=True, help="Birth date (YYYY-MM-DD)")
@click.option("--mrn", required=True, help="Medical Record Number")
@click.pass_context
def create_patient(ctx, name, gender, birthdate, mrn):
    """Crear un paciente."""
    client = ctx.obj["client"]

    patient = {
        "resourceType": "Patient",
        "identifier": [
            {
                "system": "http://hospital.example.com/mrn",
                "value": mrn,
            }
        ],
        "name": [
            {
                "use": "official",
                "family": name.split()[-1],
                "given": name.split()[:-1],
            }
        ],
        "gender": gender,
        "birthDate": birthdate,
    }

    try:
        result = client.create("Patient", patient)
        click.echo(click.style("✅ Paciente creado:", fg="green"))
        click.echo(json.dumps(result, indent=2))
        logger.info(f"Patient created: {result.get('id')}")
    except Exception as e:
        click.echo(click.style(f"❌ Error: {str(e)}", fg="red"))
        logger.error(str(e))


@cli.command()
@click.option("--resource-type", required=True, help="Resource type (Patient, Observation)")
@click.option("--name", help="Search by name (for Patient)")
@click.option("--code", help="Search by code (for Observation)")
@click.pass_context
def search(ctx, resource_type, name, code):
    """Buscar recursos."""
    client = ctx.obj["client"]
    params = {}

    if name:
        params["name"] = name
    if code:
        params["code"] = code

    try:
        result = client.search(resource_type, params)
        total = result.get("total", 0)
        click.echo(click.style(f"✅ Encontrados {total} resultados:", fg="green"))

        for entry in result.get("entry", []):
            resource = entry.get("resource", {})
            click.echo(f"  - {resource.get('id')}: {resource.get('resourceType')}")

        logger.info(f"Search completed: {total} results")
    except Exception as e:
        click.echo(click.style(f"❌ Error: {str(e)}", fg="red"))
        logger.error(str(e))


@cli.command()
@click.option("--file", required=True, help="JSON file to validate")
@click.pass_context
def validate(ctx, file):
    """Validar un recurso."""
    client = ctx.obj["client"]

    try:
        with open(file, "r") as f:
            resource = json.load(f)

        resource_type = resource.get("resourceType")
        result = client.validate(resource_type, resource)

        issues = result.get("issue", [])
        if not issues:
            click.echo(click.style("✅ Recurso válido", fg="green"))
        else:
            click.echo(click.style("❌ Errores de validación:", fg="red"))
            for issue in issues:
                click.echo(f"  - {issue.get('severity')}: {issue.get('details', {}).get('text')}")

        logger.info(f"Validation completed: {len(issues)} issues")
    except Exception as e:
        click.echo(click.style(f"❌ Error: {str(e)}", fg="red"))
        logger.error(str(e))


@cli.command()
@click.option("--file", required=True, help="CSV file to load")
@click.option("--type", required=True, help="Resource type (patients, observations)")
@click.pass_context
def bulk_load(ctx, file, type):
    """Cargar datos masivos desde CSV."""
    client = ctx.obj["client"]
    transformer = CSVTransformer()

    try:
        if type == "patients":
            resources = transformer.csv_to_patients(file)
            resource_type = "Patient"
        elif type == "observations":
            resources = transformer.csv_to_observations(file, "patient-001")
            resource_type = "Observation"
        else:
            raise ValueError(f"Unknown type: {type}")

        created = 0
        failed = 0

        with click.progressbar(resources, label="Cargando") as bar:
            for resource in bar:
                try:
                    client.create(resource_type, resource)
                    created += 1
                except Exception as e:
                    failed += 1
                    logger.error(f"Failed to create {resource_type}: {str(e)}")

        click.echo(click.style(f"✅ Cargados: {created}, Fallidos: {failed}", fg="green"))
        logger.info(f"Bulk load completed: {created} created, {failed} failed")
    except Exception as e:
        click.echo(click.style(f"❌ Error: {str(e)}", fg="red"))
        logger.error(str(e))


@cli.command()
@click.option("--resource-type", required=True, help="Resource type")
@click.option("--format", default="csv", help="Output format (csv, json)")
@click.option("--output", required=True, help="Output file")
@click.pass_context
def export(ctx, resource_type, format, output):
    """Exportar recursos."""
    client = ctx.obj["client"]

    try:
        result = client.search(resource_type, {"_count": 1000})
        entries = result.get("entry", [])

        if format == "json":
            with open(output, "w") as f:
                json.dump(entries, f, indent=2)
        elif format == "csv":
            import csv
            with open(output, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["id", "resourceType"])
                for entry in entries:
                    resource = entry.get("resource", {})
                    writer.writerow([resource.get("id"), resource.get("resourceType")])

        click.echo(click.style(f"✅ Exportados {len(entries)} recursos a {output}", fg="green"))
        logger.info(f"Export completed: {len(entries)} resources")
    except Exception as e:
        click.echo(click.style(f"❌ Error: {str(e)}", fg="red"))
        logger.error(str(e))


if __name__ == "__main__":
    cli(obj={})
```

### 4. Logger Utility (utils/logger.py)

```python
#!/usr/bin/env python3
"""
Configuración de logging.
"""

import logging
import os
from datetime import datetime


def setup_logger(name: str) -> logging.Logger:
    """Configurar logger."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Crear directorio de logs si no existe
    os.makedirs("logs", exist_ok=True)

    # Handler para archivo
    log_file = f"logs/fhir-cli-{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.INFO)

    # Handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)

    # Formato
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
```

---

## 📝 Ejemplos de Uso

### Crear un Paciente

```bash
fhir-cli create-patient \
  --name "Juan García" \
  --gender male \
  --birthdate 1980-05-15 \
  --mrn MRN123456
```

### Buscar Pacientes

```bash
fhir-cli search \
  --resource-type Patient \
  --name García
```

### Validar Recurso

```bash
fhir-cli validate --file patient.json
```

### Carga Masiva

```bash
fhir-cli bulk-load \
  --file patients.csv \
  --type patients
```

### Exportar Datos

```bash
fhir-cli export \
  --resource-type Patient \
  --format csv \
  --output patients.csv
```

---

## 📊 Archivo CSV de Ejemplo (patients.csv)

```csv
family_name,given_name,gender,birthdate,mrn
García,Juan,male,1980-05-15,MRN123456
López,María,female,1985-03-20,MRN123457
Rodríguez,Carlos,male,1990-07-10,MRN123458
```

---

## 🧪 Checklist de Testing

- [ ] Crear paciente individual
- [ ] Buscar pacientes por nombre
- [ ] Validar recurso válido
- [ ] Validar recurso inválido
- [ ] Cargar 10 pacientes desde CSV
- [ ] Cargar 20 observaciones desde CSV
- [ ] Exportar pacientes a CSV
- [ ] Exportar observaciones a JSON
- [ ] Manejar errores de conexión
- [ ] Verificar logs en archivo
- [ ] Probar con servidor local HAPI
- [ ] Probar con servidor remoto

---

## 📦 requirements.txt

```
click==8.1.7
requests==2.31.0
python-dotenv==1.0.0
fhir.resources==7.0.0
```

---

## 🚀 Instalación y Ejecución

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Instalar en modo desarrollo
pip install -e .

# Ejecutar CLI
fhir-cli --help
fhir-cli create-patient --help
```

---

## 💡 Mejoras Futuras

- [ ] Soporte para múltiples formatos (XML, YAML)
- [ ] Caché de resultados
- [ ] Sincronización bidireccional
- [ ] Webhooks para eventos
- [ ] Interfaz gráfica (TUI)
- [ ] Integración con bases de datos locales
- [ ] Soporte para perfiles FHIR personalizados

---

**¡Felicidades! Has completado el Proyecto 1: CLI Tools Suite.** 🎉
