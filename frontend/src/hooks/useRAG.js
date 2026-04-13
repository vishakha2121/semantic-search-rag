import { useState } from 'react'
import { ragAPI } from '../services/ragAPI'
import toast from 'react-hot-toast'

export const useRAG = () => {
  const [loading, setLoading] = useState(false)
  const [response, setResponse] = useState(null)
  const [error, setError] = useState(null)
  
  const generate = async (query, topK = 5) => {
    setLoading(true)
    setError(null)
    
    try {
      const result = await ragAPI.generate(query, topK)
      setResponse(result)
      return result
    } catch (err) {
      setError(err.message)
      toast.error(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }
  
  const clearResponse = () => {
    setResponse(null)
    setError(null)
  }
  
  return { generate, loading, response, error, clearResponse }
}