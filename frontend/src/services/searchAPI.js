import api from './api'

export const searchAPI = {
  semantic: async (query, topK = 10) => {
    return api.post('/search/semantic', { query, top_k: topK })
  },
  
  tfidf: async (query, topK = 10) => {
    return api.post('/search/tfidf', { query, top_k: topK })
  }
}