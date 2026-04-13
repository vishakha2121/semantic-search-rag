import { Link, useLocation } from 'react-router-dom'
import { Search, MessageSquare, BarChart3, FileText, Info, Sparkles } from 'lucide-react'

const navItems = [
  { path: '/', icon: Search, label: 'Search' },
  { path: '/rag', icon: MessageSquare, label: 'RAG Chat' },
  { path: '/evaluation', icon: BarChart3, label: 'Evaluation' },
  { path: '/documents', icon: FileText, label: 'Documents' },
  { path: '/about', icon: Info, label: 'About' },
]

export const Navbar = () => {
  const location = useLocation()

  return (
    <nav className="bg-white shadow-lg sticky top-0 z-50">
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <Link to="/" className="flex items-center space-x-2">
            <Sparkles className="h-8 w-8 text-primary-500" />
            <span className="font-bold text-xl bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
              Semantic Search RAG
            </span>
          </Link>
          
          <div className="flex space-x-1">
            {navItems.map(({ path, icon: Icon, label }) => (
              <Link
                key={path}
                to={path}
                className={`flex items-center space-x-1 px-4 py-2 rounded-lg transition-all duration-200 ${
                  location.pathname === path
                    ? 'bg-primary-500 text-white shadow-md'
                    : 'text-gray-600 hover:bg-gray-100'
                }`}
              >
                <Icon className="h-4 w-4" />
                <span className="hidden md:inline">{label}</span>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </nav>
  )
}