import { useState } from 'react'
import { searchAPI } from '../../services/searchAPI'
import { Loader2, Search } from 'lucide-react'
import toast from 'react-hot-toast'

export const QueryTester = () => {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [searchType, setSearchType] = useState('semantic')
  
  const handleTest = async () => {
    if (!query.trim()) return
    
    setLoading(true)
    try {
      const response = await (searchType === 'semantic' 
        ? searchAPI.semantic(query, 10)
        : searchAPI.tfidf(query, 10))
      setResults(response)
    } catch (error) {
      toast.error('Search failed')
    } finally {
      setLoading(false)
    }
  }
  
  return (
    <div className="card p-6">
      <h3 className="font-semibold text-lg mb-4">Manual Query Tester</h3>
      
      <div className="space-y-4">
        <div className="flex space-x-2">
          <select
            value={searchType}
            onChange={(e) => setSearchType(e.target.value)}
            className="px-3 py-2 border rounded-lg"
          >
            <option value="semantic">Semantic Search</option>
            <option value="tfidf">TF-IDF Search</option>
          </select>
          
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Enter test query..."
            className="flex-1 input-search"
          />
          
          <button
            onClick={handleTest}
            disabled={loading}
            className="btn-primary"
          >
            {loading ? <Loader2 className="h-5 w-5 animate-spin" /> : <Search className="h-5 w-5" />}
          </button>
        </div>
        
        {results && (
          <div className="mt-4">
            <p className="text-sm text-gray-600 mb-2">
              Response time: {results.response_time_ms.toFixed(2)}ms
            </p>
            <div className="space-y-2">
              {results.results.slice(0, 5).map((result, idx) => (
                <div key={result.id} className="border-l-4 border-primary-500 pl-3 py-1">
                  <p className="font-medium">{idx + 1}. {result.title}</p>
                  <p className="text-sm text-gray-600">Score: {(result.similarity_score * 100).toFixed(1)}%</p>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}