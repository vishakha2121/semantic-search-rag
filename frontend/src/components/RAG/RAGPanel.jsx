import { useState } from 'react'
import { Send, Loader2, Sparkles } from 'lucide-react'
import { AnswerCard } from './AnswerCard'
import { SourceDocuments } from './SourceDocuments'
import { ragAPI } from '../../services/ragAPI'
import toast from 'react-hot-toast'

export const RAGPanel = () => {
  const [query, setQuery] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [response, setResponse] = useState(null)
  
  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!query.trim()) return
    
    setIsLoading(true)
    try {
      const result = await ragAPI.generate(query, 5)
      setResponse(result)
    } catch (error) {
      toast.error('Failed to generate response')
    } finally {
      setIsLoading(false)
    }
  }
  
  return (
    <div className="max-w-4xl mx-auto">
      <div className="bg-gradient-to-r from-primary-600 to-secondary-600 rounded-2xl p-8 mb-8 text-white">
        <div className="flex items-center space-x-2 mb-4">
          <Sparkles className="h-8 w-8" />
          <h1 className="text-3xl font-bold">RAG Chat Assistant</h1>
        </div>
        <p className="text-white/90">
          Ask anything! I'll search through 500K documents and generate accurate answers using Gemini AI.
        </p>
      </div>
      
      <form onSubmit={handleSubmit} className="mb-8">
        <div className="flex space-x-2">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask a question... e.g., 'What are the latest advancements in AI?'"
            className="flex-1 input-search"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading}
            className="btn-primary px-6"
          >
            {isLoading ? (
              <Loader2 className="h-5 w-5 animate-spin" />
            ) : (
              <Send className="h-5 w-5" />
            )}
          </button>
        </div>
      </form>
      
      {response && (
        <div className="space-y-6 animate-slide-up">
          <AnswerCard answer={response.answer} />
          <SourceDocuments sources={response.sources} />
        </div>
      )}
    </div>
  )
}