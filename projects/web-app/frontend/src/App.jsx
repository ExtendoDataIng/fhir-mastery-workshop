import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import PatientList from './components/PatientList'
import './App.css'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center">
                <h1 className="text-2xl font-bold text-blue-600">
                  🏥 FHIR Web App
                </h1>
              </div>
            </div>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <Routes>
            <Route path="/" element={<PatientList />} />
            {/* TODO: Agregar más rutas */}
          </Routes>
        </main>
      </div>
    </Router>
  )
}

export default App
