import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import { ResultsList } from '../../frontend/src/components/Results/ResultsList'

const mockResults = [
  {
    id: 1,
    title: 'Test Document 1',
    content: 'This is test content for document 1',
    similarity_score: 0.95,
    category: 'technology'
  },
  {
    id: 2,
    title: 'Test Document 2',
    content: 'This is test content for document 2',
    similarity_score: 0.85,
    category: 'science'
  }
]

describe('ResultsList Component', () => {
  it('renders results correctly', () => {
    render(<ResultsList results={mockResults} searchType="semantic" />)
    
    expect(screen.getByText('Test Document 1')).toBeDefined()
    expect(screen.getByText('Test Document 2')).toBeDefined()
    expect(screen.getByText(/Found 2 results/i)).toBeDefined()
  })
  
  it('shows no results message when empty', () => {
    render(<ResultsList results={[]} searchType="semantic" />)
    
    expect(screen.getByText(/No results found/i)).toBeDefined()
  })
  
  it('displays correct search type', () => {
    render(<ResultsList results={mockResults} searchType="tfidf" />)
    
    expect(screen.getByText(/TF-IDF Search/i)).toBeDefined()
  })
  
  it('renders relevance scores correctly', () => {
    render(<ResultsList results={mockResults} searchType="semantic" />)
    
    expect(screen.getByText(/95.0%/)).toBeDefined()
    expect(screen.getByText(/85.0%/)).toBeDefined()
  })
})