import { describe, it, expect, vi } from 'vitest'
import { render, screen, fireEvent } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { SearchBar } from '../../frontend/src/components/Search/SearchBar'

describe('SearchBar Component', () => {
  it('renders search input correctly', () => {
    render(<SearchBar onSearch={() => {}} isLoading={false} />)
    
    const input = screen.getByPlaceholderText(/Ask anything/i)
    expect(input).toBeDefined()
  })
  
  it('handles user input', async () => {
    const user = userEvent.setup()
    render(<SearchBar onSearch={() => {}} isLoading={false} />)
    
    const input = screen.getByPlaceholderText(/Ask anything/i)
    await user.type(input, 'test query')
    
    expect(input.value).toBe('test query')
  })
  
  it('calls onSearch when submitted', async () => {
    const mockSearch = vi.fn()
    const user = userEvent.setup()
    
    render(<SearchBar onSearch={mockSearch} isLoading={false} />)
    
    const input = screen.getByPlaceholderText(/Ask anything/i)
    await user.type(input, 'test query')
    
    const button = screen.getByRole('button', { name: /search/i })
    await user.click(button)
    
    expect(mockSearch).toHaveBeenCalledWith('test query')
  })
  
  it('disables input while loading', () => {
    render(<SearchBar onSearch={() => {}} isLoading={true} />)
    
    const input = screen.getByPlaceholderText(/Ask anything/i)
    expect(input.disabled).toBe(true)
  })
  
  it('does not submit empty query', async () => {
    const mockSearch = vi.fn()
    const user = userEvent.setup()
    
    render(<SearchBar onSearch={mockSearch} isLoading={false} />)
    
    const button = screen.getByRole('button', { name: /search/i })
    await user.click(button)
    
    expect(mockSearch).not.toHaveBeenCalled()
  })
})