import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.app.services.embedding_service import embedding_service
from backend.app.services.faiss_service import faiss_service
from backend.app.services.tfidf_service import tfidf_service

class TestSearch:
    
    def test_embedding_generation(self):
        """Test embedding generation works"""
        texts = ["This is a test document", "Another test document"]
        embeddings = embedding_service.encode(texts)
        
        assert embeddings is not None
        assert len(embeddings) == 2
        assert embeddings.shape[1] == 384  # MiniLM dimension
    
    def test_faiss_index_creation(self):
        """Test FAISS index creation and search"""
        # Create test embeddings
        import numpy as np
        test_embeddings = np.random.random((10, 384)).astype('float32')
        test_ids = list(range(10))
        
        # Add to index
        faiss_service.add_embeddings(test_embeddings, test_ids)
        
        # Search
        query_embedding = test_embeddings[0]
        indices, distances = faiss_service.search(query_embedding, 5)
        
        assert len(indices) == 5
        assert indices[0] == 0  # Most similar should be itself
    
    def test_tfidf_search(self):
        """Test TF-IDF search functionality"""
        query = "machine learning"
        indices, scores = tfidf_service.search(query, 5)
        
        assert indices is not None
        assert len(indices) <= 5
        assert len(scores) == len(indices)
    
    def test_empty_query(self):
        """Test handling of empty query"""
        with pytest.raises(Exception):
            tfidf_service.search("", 5)

if __name__ == "__main__":
    pytest.main([__file__])