import { FileText, ExternalLink } from 'lucide-react'

export const SourceDocuments = ({ sources }) => {
  return (
    <div className="card p-6">
      <h3 className="font-semibold text-lg mb-4">
        Source Documents ({sources.length})
      </h3>
      
      <div className="space-y-3">
        {sources.map((source, idx) => (
          <div key={source.id} className="border-l-4 border-primary-500 pl-4 py-2">
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center space-x-2 mb-1">
                  <FileText className="h-4 w-4 text-gray-500" />
                  <span className="text-sm font-medium text-primary-600">
                    {source.title}
                  </span>
                  <span className="text-xs text-gray-500">
                    Relevance: {(source.similarity_score * 100).toFixed(0)}%
                  </span>
                </div>
                <p className="text-sm text-gray-600 line-clamp-2">
                  {source.content}
                </p>
              </div>
              <button className="text-primary-500 hover:text-primary-600">
                <ExternalLink className="h-4 w-4" />
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}