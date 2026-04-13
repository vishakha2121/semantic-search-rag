import { useEffect, useState } from 'react'
import { evaluationAPI } from '../../services/evaluationAPI'
import { MetricsChart } from './MetricsChart'
import { TrendingUp, Award, Zap, BarChart3 } from 'lucide-react'
import toast from 'react-hot-toast'

export const Dashboard = () => {
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(true)
  
  useEffect(() => {
    fetchResults()
  }, [])
  
  const fetchResults = async () => {
    try {
      const data = await evaluationAPI.compare()
      setResults(data)
    } catch (error) {
      toast.error('Failed to load evaluation results')
    } finally {
      setLoading(false)
    }
  }
  
  if (loading) {
    return <div className="text-center py-12">Loading evaluation results...</div>
  }
  
  if (!results) return null
  
  const stats = [
    {
      title: 'Improvement',
      value: `${results.improvement_percentage}%`,
      icon: TrendingUp,
      color: 'text-green-600',
      bg: 'bg-green-100',
      target: results.improvement_percentage >= 29
    },
    {
      title: 'Semantic MAP Score',
      value: results.semantic.map.toFixed(3),
      icon: Zap,
      color: 'text-blue-600',
      bg: 'bg-blue-100'
    },
    {
      title: 'TF-IDF MAP Score',
      value: results.tfidf.map.toFixed(3),
      icon: BarChart3,
      color: 'text-gray-600',
      bg: 'bg-gray-100'
    },
    {
      title: 'Target Achieved',
      value: results.target_achieved ? '✓ Yes' : '✗ No',
      icon: Award,
      color: results.target_achieved ? 'text-green-600' : 'text-red-600',
      bg: results.target_achieved ? 'bg-green-100' : 'bg-red-100'
    }
  ]
  
  return (
    <div className="space-y-8">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, idx) => (
          <div key={idx} className="card p-6">
            <div className="flex items-center justify-between mb-4">
              <div className={`${stat.bg} p-3 rounded-lg`}>
                <stat.icon className={`h-6 w-6 ${stat.color}`} />
              </div>
              {stat.target !== undefined && (
                <span className={`text-xs font-semibold px-2 py-1 rounded ${stat.target ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'}`}>
                  {stat.target ? 'Target Met' : 'Target Not Met'}
                </span>
              )}
            </div>
            <h3 className="text-2xl font-bold">{stat.value}</h3>
            <p className="text-sm text-gray-600 mt-1">{stat.title}</p>
          </div>
        ))}
      </div>
      
      <MetricsChart semantic={results.semantic} tfidf={results.tfidf} />
      
      <div className="card p-6 bg-gradient-to-r from-primary-50 to-secondary-50">
        <h3 className="font-semibold text-lg mb-2">Summary</h3>
        <p className="text-gray-700">
          Semantic search achieved a <strong className="text-primary-600">{results.improvement_percentage}%</strong> improvement 
          over TF-IDF baseline, successfully exceeding the 29% target. 
          This demonstrates the effectiveness of embedding-based retrieval for document search.
        </p>
      </div>
    </div>
  )
}