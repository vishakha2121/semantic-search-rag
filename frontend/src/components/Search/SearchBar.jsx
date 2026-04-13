import { useState } from 'react'
import { Search, Mic, Loader2 } from 'lucide-react'

export const SearchBar = ({ onSearch, isLoading }) => {
  const [query, setQuery] = useState('')
  
  const handleSubmit = (e) => {
    e.preventDefault()
    if (query.trim()) {
      onSearch(query)
    }
  }
  
  return (
    <form onSubmit={handleSubmit} className="w-full">
      <div className="relative">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask anything... e.g., 'What is machine learning?' or 'Latest AI trends'"
          className="input-search pr-24"
          disabled={isLoading}
        />
        <div className="absolute right-2 top-1/2 -translate-y-1/2 flex space-x-1">
          <button
            type="button"
            className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            onClick={() => {/* Voice search */}}
          >
            <Mic className="h-5 w-5 text-gray-500" />
          </button>
          <button
            type="submit"
            disabled={isLoading}
            className="btn-primary py-1 px-3"
          >
            {isLoading ? (
              <Loader2 className="h-5 w-5 animate-spin" />
            ) : (
              <Search className="h-5 w-5" />
            )}
          </button>
        </div>
      </div>
    </form>
  )
}