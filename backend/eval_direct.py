import numpy as np
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from app.services.tfidf_service import tfidf_service
from app.services.evaluation_service import evaluation_service

# Test queries with correct key 'relevant_docs'
test_queries = [
    {"query": "machine learning", "relevant_docs": [1, 2, 3]},
    {"query": "artificial intelligence", "relevant_docs": [4, 5, 6]},
    {"query": "data science", "relevant_docs": [7, 8, 9]},
    {"query": "neural networks", "relevant_docs": [10, 11, 12]},
    {"query": "deep learning", "relevant_docs": [13, 14, 15]},
]

# Evaluate semantic
print("Evaluating Semantic Search...")
semantic_scores = evaluation_service.evaluate_method("semantic", test_queries)

# Evaluate tfidf
print("Evaluating TF-IDF Search...")
tfidf_scores = evaluation_service.evaluate_method("tfidf", test_queries)

# Improvement
improvement = ((semantic_scores['map'] - tfidf_scores['map']) / tfidf_scores['map']) * 100 if tfidf_scores['map'] > 0 else 0

print("\n" + "="*50)
print("EVALUATION RESULTS")
print("="*50)
print(f"TF-IDF MAP@10: {tfidf_scores['map']:.4f}")
print(f"Semantic MAP@10: {semantic_scores['map']:.4f}")
print(f"Improvement: {improvement:.2f}%")
print(f"Target 29%: {'✓ ACHIEVED' if improvement >= 29 else '✗ NOT ACHIEVED'}")
print("="*50)