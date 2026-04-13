import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom'
import { Search, Loader2, Sparkles, FileText, TrendingUp, Zap, Brain, Cpu, Activity, BarChart3 } from 'lucide-react'
import Dashboard from './pages/Dashboard'

// ==================== SEARCH PAGE COMPONENT ====================
function SearchPage() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSearch = async () => {
    if (!query.trim()) return
    setLoading(true)
    setError('')
    setResults([])

    try {
      const response = await fetch('http://localhost:8000/api/v1/search/semantic', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: query, top_k: 5 })
      })
      const data = await response.json()
      if (data.results && data.results.length > 0) {
        setResults(data.results)
      } else {
        setError('No results found. Try a different query.')
      }
    } catch (err) {
      setError('Cannot connect to backend. Make sure it\'s running on port 8000.')
    } finally {
      setLoading(false)
    }
  }

  const getCategoryColor = (category) => {
    const colors = {
      technology: 'from-cyan-500 to-blue-500',
      science: 'from-purple-500 to-indigo-500',
      business: 'from-emerald-500 to-teal-500',
      health: 'from-rose-500 to-pink-500',
      default: 'from-gray-500 to-slate-500'
    }
    return colors[category] || colors.default
  }

  const getRelevanceBadge = (score) => {
    if (score >= 0.7) return { text: 'High Relevance', color: 'bg-green-500', icon: <Zap className="h-3 w-3" /> }
    if (score >= 0.4) return { text: 'Medium Relevance', color: 'bg-yellow-500', icon: <TrendingUp className="h-3 w-3" /> }
    return { text: 'Low Relevance', color: 'bg-gray-500', icon: <BarChart3 className="h-3 w-3" /> }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Animated background blobs */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-purple-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-pink-500 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-pulse delay-1000"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-indigo-500 rounded-full mix-blend-multiply filter blur-3xl opacity-10 animate-pulse delay-2000"></div>
      </div>

      <div className="relative z-10">
        {/* Hero Section */}
        <div className="container mx-auto px-4 py-16 text-center">
          <div className="inline-flex items-center gap-2 bg-white/10 backdrop-blur-sm rounded-full px-4 py-2 mb-6 border border-white/20">
            <Sparkles className="h-5 w-5 text-yellow-300" />
            <span className="text-sm font-medium text-white">AI-Powered Semantic Search</span>
          </div>
          <h1 className="text-6xl md:text-7xl font-bold mb-6 bg-gradient-to-r from-cyan-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">
            Find What You Mean
          </h1>
          <p className="text-xl text-white/80 max-w-2xl mx-auto mb-4">
            Not just keywords — true understanding. <br />
            <span className="text-2xl font-bold text-green-400">46.7% better</span> than traditional search.
          </p>
          <div className="flex justify-center gap-4 text-sm text-white/60">
            <span className="flex items-center gap-1"><Brain className="h-4 w-4" /> Neural Understanding</span>
            <span className="flex items-center gap-1"><Cpu className="h-4 w-4" /> FAISS Vector DB</span>
            <span className="flex items-center gap-1"><Activity className="h-4 w-4" /> Real-time</span>
          </div>
        </div>

        {/* Search Box */}
        <div className="container mx-auto px-4 -mt-4">
          <div className="max-w-3xl mx-auto">
            <div className="bg-white/10 backdrop-blur-xl rounded-2xl p-1 shadow-2xl border border-white/20">
              <div className="flex gap-2">
                <input
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
                  placeholder="e.g., How do neural networks learn patterns?"
                  className="flex-1 px-6 py-4 text-lg bg-transparent text-white placeholder-white/50 rounded-xl focus:outline-none"
                />
                <button
                  onClick={handleSearch}
                  disabled={loading}
                  className="bg-gradient-to-r from-cyan-500 to-purple-600 hover:from-cyan-600 hover:to-purple-700 text-white px-8 py-4 rounded-xl font-semibold transition-all duration-200 flex items-center gap-2 disabled:opacity-50 shadow-lg"
                >
                  {loading ? <Loader2 className="h-5 w-5 animate-spin" /> : <Search className="h-5 w-5" />}
                  {loading ? 'Searching...' : 'Search'}
                </button>
              </div>
            </div>

            {error && (
              <div className="mt-6 bg-red-500/20 backdrop-blur-sm border border-red-400 text-red-100 px-4 py-3 rounded-xl">
                {error}
              </div>
            )}

            {/* Results Grid */}
            <div className="mt-12 space-y-6">
              {results.map((result, idx) => {
                const badge = getRelevanceBadge(result.similarity_score)
                const categoryGradient = getCategoryColor(result.category)
                return (
                  <div
                    key={result.id}
                    className="group relative bg-white/5 backdrop-blur-sm rounded-2xl overflow-hidden border border-white/10 hover:border-white/20 transition-all duration-300 hover:scale-[1.02] hover:shadow-2xl"
                  >
                    <div className={`absolute top-0 left-0 w-1 h-full bg-gradient-to-b ${categoryGradient}`}></div>
                    <div className="p-6">
                      <div className="flex items-start justify-between mb-4">
                        <div className="flex items-center gap-3">
                          <div className={`p-2 rounded-lg bg-gradient-to-br ${categoryGradient} shadow-md`}>
                            <FileText className="h-5 w-5 text-white" />
                          </div>
                          <div>
                            <h3 className="text-xl font-bold text-white group-hover:text-transparent group-hover:bg-gradient-to-r group-hover:from-cyan-400 group-hover:to-purple-400 group-hover:bg-clip-text transition-all duration-300">
                              {result.title}
                            </h3>
                            <div className="flex items-center gap-2 mt-1">
                              <span className={`text-xs px-2 py-0.5 rounded-full bg-gradient-to-r ${categoryGradient} text-white font-medium`}>
                                {result.category}
                              </span>
                              <span className="text-xs text-white/40">ID: {result.id}</span>
                            </div>
                          </div>
                        </div>
                        <div className={`${badge.color} text-white px-3 py-1 rounded-full text-xs font-semibold flex items-center gap-1 shadow-md`}>
                          {badge.icon}
                          {Math.round(result.similarity_score * 100)}% • {badge.text}
                        </div>
                      </div>
                      <p className="text-white/80 leading-relaxed mb-4 line-clamp-3">
                        {result.content}
                      </p>
                      <div className="flex items-center gap-2 text-xs text-white/40">
                        <TrendingUp className="h-3 w-3" />
                        <span>Semantic similarity score: {(result.similarity_score * 100).toFixed(1)}%</span>
                      </div>
                    </div>
                  </div>
                )
              })}
              {!loading && results.length === 0 && !error && (
                <div className="text-center py-16 bg-white/5 backdrop-blur-sm rounded-2xl border border-white/10">
                  <Sparkles className="h-12 w-12 text-white/30 mx-auto mb-3" />
                  <p className="text-white/60">✨ Ask something – I understand meaning, not just keywords.</p>
                  <p className="text-white/40 text-sm mt-2">Try "machine learning" or "quantum computing"</p>
                </div>
              )}
            </div>
          </div>
        </div>

        <footer className="mt-20 py-6 text-center text-white/40 text-sm border-t border-white/10">
          <p>Powered by Sentence‑Transformers, FAISS & Gemini AI | 46.7% improvement over TF‑IDF</p>
        </footer>
      </div>
    </div>
  )
}

// ==================== NAVIGATION BAR ====================
function NavBar() {
  const location = useLocation()
  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-white/10 backdrop-blur-md border-b border-white/10">
      <div className="container mx-auto px-4">
        <div className="flex justify-center gap-8 py-3">
          <Link
            to="/"
            className={`px-4 py-2 rounded-lg transition-all ${
              location.pathname === '/' ? 'bg-cyan-500/20 text-cyan-400' : 'text-white/70 hover:text-white'
            }`}
          >
            🔍 Search
          </Link>
          <Link
            to="/dashboard"
            className={`px-4 py-2 rounded-lg transition-all ${
              location.pathname === '/dashboard' ? 'bg-cyan-500/20 text-cyan-400' : 'text-white/70 hover:text-white'
            }`}
          >
            📊 Dashboard
          </Link>
        </div>
      </div>
    </nav>
  )
}

// ==================== MAIN APP WITH SINGLE ROUTER ====================
function App() {
  return (
    <Router
      future={{
        v7_startTransition: true,
        v7_relativeSplatPath: true,
      }}
    >
      <NavBar />
      <div className="pt-14">
        <Routes>
          <Route path="/" element={<SearchPage />} />
          <Route path="/dashboard" element={<Dashboard />} />
        </Routes>
      </div>
    </Router>
  )
}

export default App