export const RelevanceBadge = ({ level }) => {
  const config = {
    high: { color: 'bg-green-100 text-green-800', label: 'Highly Relevant' },
    medium: { color: 'bg-yellow-100 text-yellow-800', label: 'Moderately Relevant' },
    low: { color: 'bg-gray-100 text-gray-600', label: 'Low Relevance' }
  }
  
  const { color, label } = config[level]
  
  return (
    <span className={`px-2 py-1 rounded-full text-xs font-medium ${color}`}>
      {label}
    </span>
  )
}