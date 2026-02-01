# 🏥 FHIR CLI Tools - Suite de Herramientas de Línea de Comandos

Suite completa de herramientas CLI para interactuar con servidores FHIR desde la línea de comandos.

## 📋 Características

- ✅ Crear pacientes y recursos
- ✅ Buscar recursos con parámetros
- ✅ Validar recursos FHIR
- ✅ Carga masiva desde CSV
- ✅ Exportar datos a JSON/CSV
- ✅ Interfaz amigable con Rich

## 🚀 Instalación

```bash
pip install -r requirements.txt
```

## 📖 Uso

### Crear Paciente
```bash
python -m cli.main create-patient \
  --name "María García" \
  --dob 1985-03-15 \
  --gender female \
  --mrn MRN-001
```

### Buscar Pacientes
```bash
python -m cli.main search-patients \
  --name "María" \
  --limit 10
```

### Validar Recurso
```bash
python -m cli.main validate-resource \
  --file patient.json
```

### Carga Masiva
```bash
python -m cli.main bulk-load \
  --file patients.csv \
  --resource-type Patient \
  --batch-size 10
```

### Exportar Datos
```bash
python -m cli.main export-data \
  --resource-type Patient \
  --output patients.json \
  --format json
```

## 📁 Estructura

```
cli-tools/
├── cli/
│   ├── __init__.py
│   └── main.py          # Punto de entrada CLI
├── lib/
│   ├── __init__.py
│   └── client.py        # Cliente FHIR
├── requirements.txt
└── README.md
```

## 🔧 Configuración

Crear archivo `.env`:

```
FHIR_SERVER_URL=http://localhost:8080/fhir
FHIR_USERNAME=user
FHIR_PASSWORD=password
```

## 📚 Próximos Pasos

1. Implementar métodos en `lib/client.py`
2. Completar comandos en `cli/main.py`
3. Agregar validación de entrada
4. Implementar manejo de errores
5. Agregar pruebas unitarias

## 📝 Notas

- Todos los comandos son stubs listos para implementar
- Usar la guía del proyecto para detalles de implementación
- Consultar ejemplos en `examples/scripts/`
