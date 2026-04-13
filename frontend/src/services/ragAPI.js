import api from './api'

export const ragAPI = {
  generate: async (query, topK = 5) => {
    return api.post('/rag/generate', { query, top_k: topK })
  }
}