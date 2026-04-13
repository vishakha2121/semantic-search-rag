import { create } from 'zustand'

export const useRAGStore = create((set) => ({
  query: '',
  response: null,
  loading: false,
  history: [],
  
  setQuery: (query) => set({ query }),
  setResponse: (response) => set((state) => ({
    response,
    history: [...state.history, { query: state.query, response, timestamp: new Date() }]
  })),
  setLoading: (loading) => set({ loading }),
  clearChat: () => set({ query: '', response: null, history: [] })
}))