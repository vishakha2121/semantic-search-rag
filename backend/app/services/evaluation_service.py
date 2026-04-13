import numpy as np
from typing import List, Dict, Tuple
from sklearn.metrics import average_precision_score, ndcg_score
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from app.services.tfidf_service import tfidf_service

class EvaluationService:
    def __init__(self):
        self.test_queries = []
    
    def compute_map(self, retrieved_docs: List[int], relevant_docs: List[int], k: int = 10) -> float:
        """Compute Mean Average Precision at k"""
        if not relevant_docs:
            return 0.0
        
        retrieved_k = retrieved_docs[:k]
        relevant_set = set(relevant_docs)
        
        precisions = []
        relevant_count = 0
        
        for i, doc_id in enumerate(retrieved_k):
            if doc_id in relevant_set:
                relevant_count += 1
                precision_at_i = relevant_count / (i + 1)
                precisions.append(precision_at_i)
        
        if not precisions:
            return 0.0
        
        return sum(precisions) / len(relevant_docs)
    
    def compute_ndcg(self, retrieved_docs: List[int], relevant_docs: List[int], k: int = 10) -> float:
        """Compute NDCG at k"""
        relevance_scores = [1 if doc in set(relevant_docs) else 0 for doc in retrieved_docs[:k]]
        
        if sum(relevance_scores) == 0:
            return 0.0
        
        # Calculate DCG
        dcg = sum([rel / np.log2(i + 2) for i, rel in enumerate(relevance_scores)])
        
        # Calculate IDCG
        ideal_relevance = sorted(relevance_scores, reverse=True)
        idcg = sum([rel / np.log2(i + 2) for i, rel in enumerate(ideal_relevance)])
        
        if idcg == 0:
            return 0.0
        
        return dcg / idcg
    
    def evaluate_method(self, method: str, test_queries: List[Dict]) -> Dict[str, float]:
        """Evaluate search method on test queries"""
        map_scores = []
        ndcg_scores = []
        recall_scores = []
        precision_scores = []
        
        for query_data in test_queries:
            query = query_data['query']
            relevant_docs = query_data['relevant_docs']
            
            # Get retrieved documents
            if method == 'semantic':
                query_embedding = embedding_service.encode([query])[0]
                indices, _ = faiss_service.search(query_embedding, 10)
                retrieved_docs = indices.tolist()
            else:  # tfidf
                retrieved_docs, _ = tfidf_service.search(query, 10)
            
            # Calculate metrics
            map_score = self.compute_map(retrieved_docs, relevant_docs, 10)
            ndcg_score = self.compute_ndcg(retrieved_docs, relevant_docs, 10)
            
            relevant_set = set(relevant_docs)
            retrieved_set = set(retrieved_docs[:10])
            
            recall = len(relevant_set & retrieved_set) / len(relevant_set) if relevant_set else 0
            precision = len(relevant_set & retrieved_set) / 10
            
            map_scores.append(map_score)
            ndcg_scores.append(ndcg_score)
            recall_scores.append(recall)
            precision_scores.append(precision)
        
        return {
            'map': np.mean(map_scores),
            'ndcg': np.mean(ndcg_scores),
            'recall': np.mean(recall_scores),
            'precision': np.mean(precision_scores)
        }
    
    def evaluate_single_query(self, query: str, relevant_doc_ids: List[int]) -> Dict:
        """Evaluate a single query for both methods"""
        results = {}
        
        for method in ['semantic', 'tfidf']:
            if method == 'semantic':
                query_embedding = embedding_service.encode([query])[0]
                indices, _ = faiss_service.search(query_embedding, 10)
                retrieved_docs = indices.tolist()
            else:
                retrieved_docs, _ = tfidf_service.search(query, 10)
            
            results[method] = {
                'map': self.compute_map(retrieved_docs, relevant_doc_ids),
                'ndcg': self.compute_ndcg(retrieved_docs, relevant_doc_ids),
                'retrieved_docs': retrieved_docs
            }
        
        return results

# Singleton instance
evaluation_service = EvaluationService()