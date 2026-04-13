import { create } from 'zustand'

export const useSearchStore = create((set) => ({
  searchType: 'semantic',
  query: '',
  results: null,
  loading: false,
  filters: {
    category: '',
    minScore: 0,
    topK: 10
  },
  
  setSearchType: (type) => set({ searchType: type }),
  setQuery: (query) => set({ query }),
  setResults: (results) => set({ results }),
  setLoading: (loading) => set({ loading }),
  setFilters: (filters) => set({ filters }),
  updateFilter: (key, value) => set((state) => ({
    filters: { ...state.filters, [key]: value }
  })),
  clearSearch: () => set({ query: '', results: null })
}))