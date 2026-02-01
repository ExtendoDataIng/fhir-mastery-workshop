# 🌐 Proyecto 3: Aplicación Web Clínica

**Duración:** 8 horas  
**Nivel:** Avanzado  
**Objetivo:** Construir una aplicación web interactiva para visualización y gestión de datos clínicos FHIR

---

## 📋 Descripción del Proyecto

Desarrollarás una aplicación web moderna con React que permite:
- Visualizar pacientes y observaciones
- Crear nuevos registros clínicos
- Generar gráficos y reportes
- Gestionar datos en tiempo real
- Interfaz responsiva y moderna

### Competencias que Desarrollarás

- ✅ Desarrollo con React y Vite
- ✅ Hooks personalizados (useFHIR)
- ✅ Gestión de estado
- ✅ Integración con APIs REST
- ✅ Visualización de datos (Recharts)
- ✅ Diseño responsivo (TailwindCSS)
- ✅ Dockerización de aplicaciones frontend

---

## 🏗️ Arquitectura del Proyecto

```
fhir-web-app/
├── src/
│   ├── main.jsx                # Punto de entrada
│   ├── App.jsx                 # Componente raíz
│   ├── index.css               # Estilos globales
│   ├── components/
│   │   ├── PatientList.jsx     # Lista de pacientes
│   │   ├── PatientForm.jsx     # Formulario de paciente
│   │   ├── ObservationChart.jsx # Gráfico de observaciones
│   │   ├── StatsCard.jsx       # Tarjeta de estadísticas
│   │   ├── Header.jsx          # Encabezado
│   │   └── Sidebar.jsx         # Barra lateral
│   ├── hooks/
│   │   └── useFHIR.js          # Hook personalizado FHIR
│   ├── services/
│   │   └── api.js              # Servicio de API
│   ├── pages/
│   │   ├── Dashboard.jsx       # Panel principal
│   │   ├── Patients.jsx        # Página de pacientes
│   │   ├── Observations.jsx    # Página de observaciones
│   │   └── Stats.jsx           # Página de estadísticas
│   └── utils/
│       └── formatters.js       # Funciones de formato
├── public/
│   └── index.html
├── Dockerfile
├── docker-compose.yml
├── vite.config.js
├── tailwind.config.js
├── package.json
└── README.md
```

---

## 💻 Implementación Completa

### 1. Servicio de API (src/services/api.js)

```javascript
/**
 * Servicio de API para comunicación con backend FHIR.
 */

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

class FHIRAPIService {
  /**
   * Crear un paciente.
   */
  async createPatient(patientData) {
    const response = await fetch(`${API_BASE_URL}/patients/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(patientData),
    });

    if (!response.ok) {
      throw new Error(`Error creating patient: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Obtener un paciente.
   */
  async getPatient(patientId) {
    const response = await fetch(`${API_BASE_URL}/patients/${patientId}`);

    if (!response.ok) {
      throw new Error(`Error fetching patient: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Buscar pacientes.
   */
  async searchPatients(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const response = await fetch(`${API_BASE_URL}/patients/?${queryString}`);

    if (!response.ok) {
      throw new Error(`Error searching patients: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Crear una observación.
   */
  async createObservation(observationData) {
    const response = await fetch(`${API_BASE_URL}/observations/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(observationData),
    });

    if (!response.ok) {
      throw new Error(`Error creating observation: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Buscar observaciones.
   */
  async searchObservations(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const response = await fetch(`${API_BASE_URL}/observations/?${queryString}`);

    if (!response.ok) {
      throw new Error(`Error searching observations: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Obtener estadísticas.
   */
  async getStats() {
    const response = await fetch(`${API_BASE_URL}/stats/`);

    if (!response.ok) {
      throw new Error(`Error fetching stats: ${response.statusText}`);
    }

    return response.json();
  }

  /**
   * Health check.
   */
  async healthCheck() {
    const response = await fetch(`${API_BASE_URL}/health`);
    return response.ok;
  }
}

export default new FHIRAPIService();
```

### 2. Hook Personalizado (src/hooks/useFHIR.js)

```javascript
/**
 * Hook personalizado para operaciones FHIR.
 */

import { useState, useCallback, useEffect } from 'react';
import apiService from '../services/api';

export function useFHIR() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);

  const createPatient = useCallback(async (patientData) => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.createPatient(patientData);
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const getPatient = useCallback(async (patientId) => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.getPatient(patientId);
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const searchPatients = useCallback(async (params) => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.searchPatients(params);
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const createObservation = useCallback(async (observationData) => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.createObservation(observationData);
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const searchObservations = useCallback(async (params) => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.searchObservations(params);
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  const getStats = useCallback(async () => {
    setLoading(true);
    setError(null);

    try {
      const result = await apiService.getStats();
      setData(result);
      return result;
    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, []);

  return {
    loading,
    error,
    data,
    createPatient,
    getPatient,
    searchPatients,
    createObservation,
    searchObservations,
    getStats,
  };
}
```

### 3. Componente PatientForm (src/components/PatientForm.jsx)

```jsx
/**
 * Formulario para crear pacientes.
 */

import { useState } from 'react';
import { useFHIR } from '../hooks/useFHIR';

export default function PatientForm({ onSuccess }) {
  const { createPatient, loading, error } = useFHIR();
  const [formData, setFormData] = useState({
    family_name: '',
    given_name: '',
    gender: 'male',
    birthdate: '',
    mrn: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      await createPatient(formData);
      setFormData({
        family_name: '',
        given_name: '',
        gender: 'male',
        birthdate: '',
        mrn: '',
      });
      onSuccess?.();
    } catch (err) {
      console.error('Error creating patient:', err);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-2xl font-bold mb-4">Crear Paciente</h2>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700">
              Apellido
            </label>
            <input
              type="text"
              name="family_name"
              value={formData.family_name}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 border p-2"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700">
              Nombre
            </label>
            <input
              type="text"
              name="given_name"
              value={formData.given_name}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 border p-2"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700">
              Género
            </label>
            <select
              name="gender"
              value={formData.gender}
              onChange={handleChange}
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 border p-2"
            >
              <option value="male">Masculino</option>
              <option value="female">Femenino</option>
              <option value="other">Otro</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700">
              Fecha de Nacimiento
            </label>
            <input
              type="date"
              name="birthdate"
              value={formData.birthdate}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 border p-2"
            />
          </div>

          <div className="col-span-2">
            <label className="block text-sm font-medium text-gray-700">
              Número de Historia Clínica
            </label>
            <input
              type="text"
              name="mrn"
              value={formData.mrn}
              onChange={handleChange}
              required
              className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-blue-500 focus:ring-blue-500 border p-2"
            />
          </div>
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700 disabled:bg-gray-400"
        >
          {loading ? 'Creando...' : 'Crear Paciente'}
        </button>
      </form>
    </div>
  );
}
```

### 4. Componente PatientList (src/components/PatientList.jsx)

```jsx
/**
 * Lista de pacientes.
 */

import { useEffect, useState } from 'react';
import { useFHIR } from '../hooks/useFHIR';

export default function PatientList() {
  const { searchPatients, loading, error, data } = useFHIR();
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    const timer = setTimeout(() => {
      if (searchTerm) {
        searchPatients({ name: searchTerm });
      } else {
        searchPatients({});
      }
    }, 500);

    return () => clearTimeout(timer);
  }, [searchTerm, searchPatients]);

  const patients = data?.entry?.map((entry) => entry.resource) || [];

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-2xl font-bold mb-4">Pacientes</h2>

      <div className="mb-4">
        <input
          type="text"
          placeholder="Buscar paciente..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full px-4 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      {loading ? (
        <div className="text-center py-4">Cargando...</div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-gray-100">
              <tr>
                <th className="px-4 py-2 text-left">ID</th>
                <th className="px-4 py-2 text-left">Nombre</th>
                <th className="px-4 py-2 text-left">Género</th>
                <th className="px-4 py-2 text-left">Fecha de Nacimiento</th>
              </tr>
            </thead>
            <tbody>
              {patients.map((patient) => (
                <tr key={patient.id} className="border-b hover:bg-gray-50">
                  <td className="px-4 py-2">{patient.id}</td>
                  <td className="px-4 py-2">
                    {patient.name?.[0]?.family} {patient.name?.[0]?.given?.[0]}
                  </td>
                  <td className="px-4 py-2">{patient.gender}</td>
                  <td className="px-4 py-2">{patient.birthDate}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

### 5. Componente ObservationChart (src/components/ObservationChart.jsx)

```jsx
/**
 * Gráfico de observaciones.
 */

import { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { useFHIR } from '../hooks/useFHIR';

export default function ObservationChart({ patientId }) {
  const { searchObservations, loading, error, data } = useFHIR();
  const [chartData, setChartData] = useState([]);

  useEffect(() => {
    if (patientId) {
      searchObservations({ patient_id: patientId });
    }
  }, [patientId, searchObservations]);

  useEffect(() => {
    if (data?.entry) {
      const observations = data.entry.map((entry) => entry.resource);
      const formatted = observations.map((obs) => ({
        date: new Date(obs.effectiveDateTime).toLocaleDateString(),
        value: obs.valueQuantity?.value || 0,
        code: obs.code?.coding?.[0]?.display || 'Unknown',
      }));
      setChartData(formatted);
    }
  }, [data]);

  if (loading) return <div>Cargando gráfico...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <h2 className="text-2xl font-bold mb-4">Observaciones</h2>

      {chartData.length > 0 ? (
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey="value" stroke="#8884d8" />
          </LineChart>
        </ResponsiveContainer>
      ) : (
        <div className="text-center py-8 text-gray-500">
          No hay observaciones disponibles
        </div>
      )}
    </div>
  );
}
```

### 6. Componente StatsCard (src/components/StatsCard.jsx)

```jsx
/**
 * Tarjeta de estadísticas.
 */

import { useEffect } from 'react';
import { useFHIR } from '../hooks/useFHIR';

export default function StatsCard() {
  const { getStats, loading, error, data } = useFHIR();

  useEffect(() => {
    getStats();
  }, [getStats]);

  if (loading) return <div>Cargando estadísticas...</div>;
  if (error) return <div className="text-red-600">{error}</div>;

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div className="bg-blue-50 rounded-lg shadow p-6">
        <h3 className="text-gray-600 text-sm font-medium">Total de Pacientes</h3>
        <p className="text-3xl font-bold text-blue-600">{data?.total_patients || 0}</p>
      </div>

      <div className="bg-green-50 rounded-lg shadow p-6">
        <h3 className="text-gray-600 text-sm font-medium">Total de Observaciones</h3>
        <p className="text-3xl font-bold text-green-600">{data?.total_observations || 0}</p>
      </div>

      <div className="bg-purple-50 rounded-lg shadow p-6">
        <h3 className="text-gray-600 text-sm font-medium">Última Actualización</h3>
        <p className="text-sm text-purple-600">
          {data?.last_updated ? new Date(data.last_updated).toLocaleString() : 'N/A'}
        </p>
      </div>
    </div>
  );
}
```

### 7. Componente Principal App (src/App.jsx)

```jsx
/**
 * Componente raíz de la aplicación.
 */

import { useState } from 'react';
import PatientForm from './components/PatientForm';
import PatientList from './components/PatientList';
import ObservationChart from './components/ObservationChart';
import StatsCard from './components/StatsCard';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [selectedPatientId, setSelectedPatientId] = useState(null);

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">
            🏥 Aplicación Clínica FHIR
          </h1>
        </div>
      </header>

      {/* Navigation */}
      <nav className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4">
          <div className="flex space-x-8">
            <button
              onClick={() => setActiveTab('dashboard')}
              className={`py-4 px-2 border-b-2 font-medium text-sm ${
                activeTab === 'dashboard'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Panel
            </button>
            <button
              onClick={() => setActiveTab('patients')}
              className={`py-4 px-2 border-b-2 font-medium text-sm ${
                activeTab === 'patients'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Pacientes
            </button>
            <button
              onClick={() => setActiveTab('observations')}
              className={`py-4 px-2 border-b-2 font-medium text-sm ${
                activeTab === 'observations'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              Observaciones
            </button>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8">
        {activeTab === 'dashboard' && (
          <div className="space-y-8">
            <StatsCard />
            <PatientForm onSuccess={() => setActiveTab('patients')} />
          </div>
        )}

        {activeTab === 'patients' && (
          <div className="space-y-8">
            <PatientList />
          </div>
        )}

        {activeTab === 'observations' && (
          <div className="space-y-8">
            <ObservationChart patientId={selectedPatientId} />
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
```

---

## 🐳 Docker Setup

### Dockerfile

```dockerfile
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

EXPOSE 5173

CMD ["npm", "run", "dev"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  fhir-web:
    build: .
    ports:
      - "5173:5173"
    environment:
      VITE_API_URL: http://localhost:8000
    volumes:
      - ./src:/app/src
    depends_on:
      - fhir-api

  fhir-api:
    image: fhir-api:latest
    ports:
      - "8000:8000"
    environment:
      FHIR_SERVER_URL: http://hapi-fhir:8080/fhir
```

---

## 📦 package.json

```json
{
  "name": "fhir-web-app",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "recharts": "^2.10.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.0",
    "vite": "^5.0.0",
    "tailwindcss": "^3.3.0",
    "postcss": "^8.4.31",
    "autoprefixer": "^10.4.16"
  }
}
```

---

## 🚀 Ejecución

```bash
# Instalar dependencias
npm install

# Desarrollo
npm run dev

# Build para producción
npm run build

# Con Docker
docker-compose up
```

---

## 📊 Características Principales

✅ **Dashboard Interactivo**
- Estadísticas en tiempo real
- Gráficos de observaciones
- Información de pacientes

✅ **Gestión de Pacientes**
- Crear nuevos pacientes
- Buscar y filtrar
- Ver detalles

✅ **Visualización de Datos**
- Gráficos con Recharts
- Tablas responsivas
- Tarjetas de estadísticas

✅ **Interfaz Moderna**
- Diseño con TailwindCSS
- Responsiva
- Accesible

---

**¡Felicidades! Has completado el Proyecto 3: Aplicación Web Clínica.** 🎉

---

## 📚 Resumen de los 3 Proyectos

| Proyecto | Duración | Tecnologías | Resultado |
|----------|----------|------------|-----------|
| **CLI Tools** | 4 horas | Python, Click, CSV | Suite de herramientas CLI |
| **API + Pipeline** | 6 horas | FastAPI, ETL, Docker | Servicio REST con ingesta |
| **Web App** | 8 horas | React, Vite, TailwindCSS | Aplicación web interactiva |

**Total: 18 horas de desarrollo práctico**

Ahora tienes una suite completa de herramientas FHIR lista para producción. 🚀
