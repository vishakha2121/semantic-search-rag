import { motion, AnimatePresence } from 'framer-motion'
import { ResultCard } from './ResultCard'

export const ResultsList = ({ results, searchType }) => {
  if (!results || results.length === 0) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">No results found. Try a different query!</p>
      </div>
    )
  }
  
  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center mb-4">
        <p className="text-sm text-gray-600">
          Found {results.length} results
        </p>
        <p className="text-xs text-gray-500">
          Using {searchType === 'semantic' ? 'Semantic Search' : 'TF-IDF Search'}
        </p>
      </div>
      
      <AnimatePresence>
        {results.map((result, index) => (
          <motion.div
            key={result.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.05 }}
            exit={{ opacity: 0 }}
          >
            <ResultCard result={result} index={index} />
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  )
}