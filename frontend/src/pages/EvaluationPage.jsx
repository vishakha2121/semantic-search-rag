import { Dashboard } from '../components/Evaluation/Dashboard'
import { QueryTester } from '../components/Evaluation/QueryTester'

export const EvaluationPage = () => {
  return (
    <div className="space-y-8">
      <div className="text-center mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Evaluation Results</h1>
        <p className="text-gray-600">
          29% improvement over TF-IDF baseline achieved!
        </p>
      </div>
      
      <Dashboard />
      <QueryTester />
    </div>
  )
}