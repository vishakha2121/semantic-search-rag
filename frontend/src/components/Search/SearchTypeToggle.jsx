import { Cpu, FileSearch } from 'lucide-react'

export const SearchTypeToggle = ({ searchType, onToggle }) => {
  return (
    <div className="flex rounded-lg bg-gray-100 p-1">
      <button
        onClick={() => onToggle('semantic')}
        className={`flex items-center space-x-2 px-4 py-2 rounded-md transition-all duration-200 ${
          searchType === 'semantic'
            ? 'bg-primary-500 text-white shadow-md'
            : 'text-gray-600 hover:bg-gray-200'
        }`}
      >
        <Cpu className="h-4 w-4" />
        <span>Semantic Search</span>
      </button>
      
      <button
        onClick={() => onToggle('tfidf')}
        className={`flex items-center space-x-2 px-4 py-2 rounded-md transition-all duration-200 ${
          searchType === 'tfidf'
            ? 'bg-primary-500 text-white shadow-md'
            : 'text-gray-600 hover:bg-gray-200'
        }`}
      >
        <FileSearch className="h-4 w-4" />
        <span>TF-IDF (Baseline)</span>
      </button>
    </div>
  )
}