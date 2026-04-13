import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'

export const MetricsChart = ({ semantic, tfidf }) => {
  const data = [
    {
      name: 'MAP@10',
      'Semantic Search': semantic.map,
      'TF-IDF': tfidf.map,
    },
    {
      name: 'NDCG@10',
      'Semantic Search': semantic.ndcg,
      'TF-IDF': tfidf.ndcg,
    },
    {
      name: 'Recall@10',
      'Semantic Search': semantic.recall,
      'TF-IDF': tfidf.recall,
    },
    {
      name: 'Precision@10',
      'Semantic Search': semantic.precision,
      'TF-IDF': tfidf.precision,
    },
  ]
  
  return (
    <div className="card p-6">
      <h3 className="font-semibold text-lg mb-4">Performance Comparison</h3>
      <ResponsiveContainer width="100%" height={400}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="Semantic Search" fill="#3b82f6" />
          <Bar dataKey="TF-IDF" fill="#9ca3af" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}