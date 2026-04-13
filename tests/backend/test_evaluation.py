import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from backend.app.services.evaluation_service import evaluation_service

class TestEvaluation:
    
    def test_map_calculation(self):
        """Test MAP score calculation"""
        retrieved = [1, 2, 3, 4, 5]
        relevant = [1, 3, 5, 7, 9]
        
        map_score = evaluation_service.compute_map(retrieved, relevant, 5)
        
        assert 0 <= map_score <= 1
        assert isinstance(map_score, float)
    
    def test_ndcg_calculation(self):
        """Test NDCG score calculation"""
        retrieved = [1, 2, 3, 4, 5]
        relevant = [1, 2, 3]
        
        ndcg = evaluation_service.compute_ndcg(retrieved, relevant, 5)
        
        assert 0 <= ndcg <= 1
    
    def test_perfect_retrieval(self):
        """Test perfect retrieval case"""
        retrieved = [1, 2, 3, 4, 5]
        relevant = [1, 2, 3, 4, 5]
        
        map_score = evaluation_service.compute_map(retrieved, relevant, 5)
        ndcg = evaluation_service.compute_ndcg(retrieved, relevant, 5)
        
        assert map_score == 1.0
        assert ndcg == 1.0
    
    def test_no_relevant_docs(self):
        """Test when no relevant documents exist"""
        retrieved = [1, 2, 3, 4, 5]
        relevant = []
        
        map_score = evaluation_service.compute_map(retrieved, relevant, 5)
        ndcg = evaluation_service.compute_ndcg(retrieved, relevant, 5)
        
        assert map_score == 0.0
        assert ndcg == 0.0

if __name__ == "__main__":
    pytest.main([__file__])