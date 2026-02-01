# 🎨 FHIR Web App - Frontend

Aplicación web moderna para gestión de datos FHIR con React 18 y Vite.

## 📋 Características

- ✅ React 18 con Vite
- ✅ Tailwind CSS para estilos
- ✅ React Router para navegación
- ✅ Custom hooks para FHIR
- ✅ Recharts para visualización

## 🚀 Instalación

```bash
npm install
```

## 📖 Desarrollo

```bash
npm run dev
```

Abre http://localhost:5173 en tu navegador.

## 🏗️ Build

```bash
npm run build
```

## 📁 Estructura

```
frontend/
├── src/
│   ├── App.jsx              # Componente principal
│   ├── components/
│   │   └── PatientList.jsx  # Componente de lista
│   ├── hooks/
│   │   └── useFHIR.js       # Hook personalizado
│   └── App.css
├── package.json
└── README.md
```

## 🔧 Configuración

Crear archivo `.env.local`:

```
VITE_API_URL=http://localhost:8000/api/v1
```

## 📚 Próximos Pasos

1. Implementar componentes adicionales
2. Agregar más hooks
3. Implementar rutas
4. Agregar validación de formularios
5. Agregar pruebas

## 📝 Notas

- Todos los componentes son stubs listos para implementar
- Usar Tailwind CSS para estilos
- Consultar ejemplos en `examples/payloads/`
