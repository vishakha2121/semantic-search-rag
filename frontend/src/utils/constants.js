export const API_ENDPOINTS = {
  SEARCH_SEMANTIC: '/search/semantic',
  SEARCH_TFIDF: '/search/tfidf',
  RAG_GENERATE: '/rag/generate',
  EVALUATION_COMPARE: '/evaluation/compare',
  DOCUMENTS: '/documents',
}

export const SEARCH_TYPES = {
  SEMANTIC: 'semantic',
  TFIDF: 'tfidf'
}

export const CATEGORIES = [
  'technology', 'science', 'business', 'health', 'education', 'sports'
]

export const DEFAULT_TOP_K = 10

export const MAX_RESULTS = 50

export const DEBOUNCE_DELAY = 500

export const APP_NAME = 'Semantic Search RAG'
export const APP_VERSION = '1.0.0'