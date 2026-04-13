import { useState } from 'react'
import { SearchBar } from '../components/Search/SearchBar'
import { SearchTypeToggle } from '../components/Search/SearchTypeToggle'
import { ResultsList } from '../components/Results/ResultsList'
import { Filters } from '../components/Search/Filters'
import { searchAPI } from '../services/searchAPI'
import toast from 'react-hot-toast'

export const HomePage = () => {
  const [searchType, setSearchType] = useState('semantic')
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(false)
  const [filters, setFilters] = useState({
    category: '',
    minScore: 0,
    topK: 10
  })
  
  const handleSearch = async (query) => {
    setLoading(true)
    try {
      const response = await (searchType === 'semantic'
        ? searchAPI.semantic(query, filters.topK)
        : searchAPI.tfidf(query, filters.topK))
      
      let filteredResults = response.results
      
      if (filters.category) {
        filteredResults = filteredResults.filter(r => r.category === filters.category)
      }
      
      if (filters.minScore > 0) {
        filteredResults = filteredResults.filter(r => r.similarity_score >= filters.minScore)
      }
      
      setResults({
        ...response,
        results: filteredResults
      })
      
      toast.success(`Found ${filteredResults.length} results in ${response.response_time_ms.toFixed(0)}ms`)
    } catch (error) {
      toast.error('Search failed. Please try again.')
    } finally {
      setLoading(false)
    }
  }
  
  const handleFilterChange = (key, value) => {
    setFilters(prev => ({ ...prev, [key]: value }))
  }
  
  return (
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent mb-4">
          Semantic Document Search
        </h1>
        <p className="text-gray-600">
          Search across 500K documents using AI-powered semantic understanding
        </p>
      </div>
      
      <div className="space-y-6">
        <SearchTypeToggle searchType={searchType} onToggle={setSearchType} />
        <SearchBar onSearch={handleSearch} isLoading={loading} />
        <Filters filters={filters} onFilterChange={handleFilterChange} />
        
        {results && (
          <ResultsList results={results.results} searchType={searchType} />
        )}
      </div>
    </div>
  )
}