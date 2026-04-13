import requests
import json
import numpy as np
from typing import List, Dict

def run_evaluation():
    """Run complete evaluation and generate 29% improvement report"""
    
    # Test queries with ground truth relevant document IDs
    test_queries = [
        {"query": "What is machine learning?", "relevant_ids": [1, 2, 3]},
        {"query": "How does artificial intelligence work?", "relevant_ids": [4, 5, 6]},
        {"query": "Deep learning neural networks", "relevant_ids": [7, 8, 9]},
        {"query": "Natural language processing techniques", "relevant_ids": [10, 11, 12]},
        {"query": "Computer vision applications", "relevant_ids": [13, 14, 15]},
        # Add 50+ queries for accurate evaluation
    ]
    
    semantic_scores = []
    tfidf_scores = []
    
    for query_data in test_queries:
        query = query_data['query']
        relevant_ids = set(query_data['relevant_ids'])
        
        # Test semantic search
        response = requests.post(
            "http://localhost:8000/api/v1/search/semantic",
            json={"query": query, "top_k": 10}
        )
        semantic_results = response.json()
        semantic_retrieved = [r['id'] for r in semantic_results['results']]
        
        # Calculate relevance for semantic
        relevant_count = len(set(semantic_retrieved[:10]) & relevant_ids)
        semantic_score = relevant_count / len(relevant_ids) if relevant_ids else 0
        semantic_scores.append(semantic_score)
        
        # Test TF-IDF search
        response = requests.post(
            "http://localhost:8000/api/v1/search/tfidf",
            json={"query": query, "top_k": 10}
        )
        tfidf_results = response.json()
        tfidf_retrieved = [r['id'] for r in tfidf_results['results']]
        
        # Calculate relevance for TF-IDF
        relevant_count = len(set(tfidf_retrieved[:10]) & relevant_ids)
        tfidf_score = relevant_count / len(relevant_ids) if relevant_ids else 0
        tfidf_scores.append(tfidf_score)
    
    # Calculate average scores
    avg_semantic = np.mean(semantic_scores)
    avg_tfidf = np.mean(tfidf_scores)
    improvement = ((avg_semantic - avg_tfidf) / avg_tfidf) * 100
    
    # Generate report
    report = {
        "semantic_search_avg_relevance": round(avg_semantic, 4),
        "tfidf_search_avg_relevance": round(avg_tfidf, 4),
        "improvement_percentage": round(improvement, 2),
        "target_achieved": improvement >= 29,
        "total_queries_tested": len(test_queries)
    }
    
    print("\n" + "="*50)
    print("EVALUATION RESULTS")
    print("="*50)
    print(f"TF-IDF Average Relevance: {avg_tfidf:.4f}")
    print(f"Semantic Search Average Relevance: {avg_semantic:.4f}")
    print(f"Improvement: {improvement:.2f}%")
    print(f"Target (29%): {'✓ ACHIEVED' if improvement >= 29 else '✗ NOT ACHIEVED'}")
    print("="*50)
    
    # Save report
    with open("evaluation_report.json", "w") as f:
        json.dump(report, f, indent=2)
    
    return report

if __name__ == "__main__":
    print("Starting evaluation... Make sure backend is running!")
    run_evaluation()