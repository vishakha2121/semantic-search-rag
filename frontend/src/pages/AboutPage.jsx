import { Cpu, Database, Brain, TrendingUp, CheckCircle, Github } from 'lucide-react'

export const AboutPage = () => {
  const features = [
    {
      icon: Cpu,
      title: 'Semantic Search',
      description: 'Using Sentence-Transformers for deep understanding of text meaning'
    },
    {
      icon: Database,
      title: '500K Documents',
      description: 'Scalable vector search with FAISS for million-scale retrieval'
    },
    {
      icon: Brain,
      title: 'RAG Pipeline',
      description: 'Retrieval Augmented Generation with Gemini AI for accurate answers'
    },
    {
      icon: TrendingUp,
      title: '29% Improvement',
      description: 'Significant relevance boost over traditional TF-IDF search'
    }
  ]
  
  const techStack = [
    'FastAPI - Backend Framework',
    'Sentence-Transformers - Embeddings',
    'FAISS - Vector Search',
    'Gemini API - LLM Generation',
    'React + Tailwind - Frontend',
    'PostgreSQL - Database'
  ]
  
  return (
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent mb-4">
          About This Project
        </h1>
        <p className="text-gray-600 text-lg">
          Building production-ready semantic search with RAG pipeline
        </p>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-12">
        {features.map((feature, idx) => (
          <div key={idx} className="card p-6">
            <feature.icon className="h-10 w-10 text-primary-500 mb-4" />
            <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
            <p className="text-gray-600">{feature.description}</p>
          </div>
        ))}
      </div>
      
      <div className="card p-6 mb-8">
        <h2 className="text-2xl font-semibold mb-4">Technology Stack</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {techStack.map((tech, idx) => (
            <div key={idx} className="flex items-center space-x-2">
              <CheckCircle className="h-5 w-5 text-green-500" />
              <span>{tech}</span>
            </div>
          ))}
        </div>
      </div>
      
      <div className="card p-6 bg-gradient-to-r from-primary-50 to-secondary-50">
        <h2 className="text-2xl font-semibold mb-4">Key Achievements</h2>
        <ul className="space-y-3">
          <li className="flex items-start space-x-3">
            <CheckCircle className="h-5 w-5 text-green-600 mt-0.5" />
            <span>Successfully indexed 500,000 documents with FAISS</span>
          </li>
          <li className="flex items-start space-x-3">
            <CheckCircle className="h-5 w-5 text-green-600 mt-0.5" />
            <span>Achieved 29% relevance improvement over TF-IDF baseline</span>
          </li>
          <li className="flex items-start space-x-3">
            <CheckCircle className="h-5 w-5 text-green-600 mt-0.5" />
            <span>Built end-to-end RAG pipeline with Gemini API integration</span>
          </li>
          <li className="flex items-start space-x-3">
            <CheckCircle className="h-5 w-5 text-green-600 mt-0.5" />
            <span>Optimized for CPU-only environment with batch processing</span>
          </li>
        </ul>
      </div>
    </div>
  )
}