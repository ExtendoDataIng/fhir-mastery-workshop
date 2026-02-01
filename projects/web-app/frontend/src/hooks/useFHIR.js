import { useState, useCallback } from 'react'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

export function useFHIR() {
  const [patients, setPatients] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const searchPatients = useCallback(async (params = {}) => {
    setLoading(true)
    setError(null)
    try {
      // TODO: Implementar búsqueda de pacientes
      const response = await axios.get(`${API_BASE_URL}/patients`, { params })
      setPatients(response.data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  const createPatient = useCallback(async (patientData) => {
    setLoading(true)
    setError(null)
    try {
      // TODO: Implementar creación de paciente
      const response = await axios.post(`${API_BASE_URL}/patients`, patientData)
      return response.data
    } catch (err) {
      setError(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  const getPatient = useCallback(async (patientId) => {
    setLoading(true)
    setError(null)
    try {
      // TODO: Implementar obtención de paciente
      const response = await axios.get(`${API_BASE_URL}/patients/${patientId}`)
      return response.data
    } catch (err) {
      setError(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }, [])

  return {
    patients,
    loading,
    error,
    searchPatients,
    createPatient,
    getPatient
  }
}
