import api from './api'

export const evaluationAPI = {
  compare: async () => {
    return api.get('/evaluation/compare')
  },
  
  testQuery: async (query, relevantDocIds) => {
    return api.post('/evaluation/test-query', { query, relevant_doc_ids: relevantDocIds })
  }
}