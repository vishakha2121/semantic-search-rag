import { useState } from 'react'
import { searchAPI } from '../services/searchAPI'
import toast from 'react-hot-toast'

export const useSearch = () => {
  const [loading, setLoading] = useState(false)
  const [results, setResults] = useState(null)
  const [error, setError] = useState(null)
  
  const search = async (query, type = 'semantic', topK = 10) => {
    setLoading(true)
    setError(null)
    
    try {
      const response = await (type === 'semantic'
        ? searchAPI.semantic(query, topK)
        : searchAPI.tfidf(query, topK))
      
      setResults(response)
      return response
    } catch (err) {
      setError(err.message)
      toast.error(err.message)
      throw err
    } finally {
      setLoading(false)
    }
  }
  
  const clearResults = () => {
    setResults(null)
    setError(null)
  }
  
  return { search, loading, results, error, clearResults }
}