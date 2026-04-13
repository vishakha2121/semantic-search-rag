import { Filter, ChevronDown, ChevronUp } from 'lucide-react'
import { useState } from 'react'

export const Filters = ({ filters, onFilterChange }) => {
  const [isOpen, setIsOpen] = useState(false)
  
  const categories = ['technology', 'science', 'business', 'health', 'education', 'sports']
  
  return (
    <div className="bg-white rounded-lg shadow-sm p-4">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="flex items-center justify-between w-full"
      >
        <div className="flex items-center space-x-2">
          <Filter className="h-5 w-5" />
          <span className="font-semibold">Filters</span>
        </div>
        {isOpen ? <ChevronUp /> : <ChevronDown />}
      </button>
      
      {isOpen && (
        <div className="mt-4 space-y-4 animate-fade-in">
          <div>
            <label className="block text-sm font-medium mb-2">Category</label>
            <select
              value={filters.category}
              onChange={(e) => onFilterChange('category', e.target.value)}
              className="w-full px-3 py-2 border rounded-lg"
            >
              <option value="">All</option>
              {categories.map(cat => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-2">
              Min Relevance: {(filters.minScore * 100).toFixed(0)}%
            </label>
            <input
              type="range"
              min="0"
              max="1"
              step="0.05"
              value={filters.minScore}
              onChange={(e) => onFilterChange('minScore', parseFloat(e.target.value))}
              className="w-full"
            />
          </div>
        </div>
      )}
    </div>
  )
}