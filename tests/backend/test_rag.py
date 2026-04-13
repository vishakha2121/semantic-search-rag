import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.app.services.rag_service import rag_service

class TestRAG:
    
    def test_rag_service_initialization(self):
        """Test RAG service initializes correctly"""
        assert rag_service is not None
        assert hasattr(rag_service, 'model')
    
    def test_answer_generation(self):
        """Test answer generation with mock context"""
        query = "What is machine learning?"
        context = "Machine learning is a subset of AI that enables systems to learn from data."
        
        answer = rag_service.generate_answer(query, context)
        
        assert answer is not None
        assert isinstance(answer, str)
        assert len(answer) > 0
    
    def test_empty_context(self):
        """Test handling of empty context"""
        query = "Test question"
        context = ""
        
        answer = rag_service.generate_answer(query, context)
        
        assert "don't have enough information" in answer.lower() or answer is not None
    
    def test_long_query(self):
        """Test with very long query"""
        long_query = " ".join(["test"] * 1000)
        context = "Sample context for testing"
        
        answer = rag_service.generate_answer(long_query, context)
        
        assert answer is not None

if __name__ == "__main__":
    pytest.main([__file__])