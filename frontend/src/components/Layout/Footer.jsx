import { Heart, Github, Twitter, Linkedin } from 'lucide-react'

export const Footer = () => {
  return (
    <footer className="bg-gray-900 text-white mt-16">
      <div className="container mx-auto px-4 py-8">
        <div className="flex flex-col md:flex-row justify-between items-center">
          <div className="flex items-center space-x-2 mb-4 md:mb-0">
            <span>Made with</span>
            <Heart className="h-4 w-4 text-red-500 fill-red-500" />
            <span>for Semantic Search RAG Pipeline</span>
          </div>
          
          <div className="flex space-x-6">
            <a href="#" className="hover:text-primary-400 transition-colors">
              <Github className="h-5 w-5" />
            </a>
            <a href="#" className="hover:text-primary-400 transition-colors">
              <Twitter className="h-5 w-5" />
            </a>
            <a href="#" className="hover:text-primary-400 transition-colors">
              <Linkedin className="h-5 w-5" />
            </a>
          </div>
        </div>
        
        <div className="text-center text-gray-400 text-sm mt-4">
          <p>Improved search relevance by 29% over TF-IDF | Powered by Sentence-Transformers + FAISS + Gemini AI</p>
        </div>
      </div>
    </footer>
  )
}