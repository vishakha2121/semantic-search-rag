import { FileText, Calendar, TrendingUp } from 'lucide-react'
import { RelevanceBadge } from './RelevanceBadge'

export const ResultCard = ({ result, index }) => {
  const getRelevanceLevel = (score) => {
    if (score >= 0.7) return 'high'
    if (score >= 0.4) return 'medium'
    return 'low'
  }
  
  return (
    <div className="card p-6 hover:shadow-xl transition-all duration-300">
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center space-x-2 mb-2">
            <span className="text-xs font-mono bg-gray-100 px-2 py-1 rounded">
              #{index + 1}
            </span>
            <RelevanceBadge level={getRelevanceLevel(result.similarity_score)} />
          </div>
          
          <h3 className="text-xl font-semibold mb-2 text-primary-700">
            {result.title}
          </h3>
          
          <p className="text-gray-600 line-clamp-3 mb-3">
            {result.content}
          </p>
          
          <div className="flex flex-wrap gap-4 text-sm text-gray-500">
            <div className="flex items-center space-x-1">
              <FileText className="h-4 w-4" />
              <span>Category: {result.category}</span>
            </div>
            
            <div className="flex items-center space-x-1">
              <TrendingUp className="h-4 w-4" />
              <span>Relevance: {(result.similarity_score * 100).toFixed(1)}%</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}