import numpy as np
from typing import List, Set, Dict

def precision_at_k(retrieved: List[int], relevant: Set[int], k: int = 10) -> float:
    """Calculate Precision@k"""
    if k == 0:
        return 0.0
    retrieved_k = retrieved[:k]
    return len(set(retrieved_k) & relevant) / k

def recall_at_k(retrieved: List[int], relevant: Set[int], k: int = 10) -> float:
    """Calculate Recall@k"""
    if not relevant:
        return 0.0
    retrieved_k = set(retrieved[:k])
    return len(retrieved_k & relevant) / len(relevant)

def f1_at_k(retrieved: List[int], relevant: Set[int], k: int = 10) -> float:
    """Calculate F1 score at k"""
    p = precision_at_k(retrieved, relevant, k)
    r = recall_at_k(retrieved, relevant, k)
    
    if p + r == 0:
        return 0.0
    return 2 * (p * r) / (p + r)

def average_precision(retrieved: List[int], relevant: Set[int]) -> float:
    """Calculate Average Precision"""
    if not relevant:
        return 0.0
    
    score = 0.0
    num_hits = 0.0
    
    for i, doc_id in enumerate(retrieved):
        if doc_id in relevant:
            num_hits += 1
            score += num_hits / (i + 1)
    
    return score / len(relevant)

def reciprocal_rank(retrieved: List[int], relevant: Set[int]) -> float:
    """Calculate Mean Reciprocal Rank"""
    for i, doc_id in enumerate(retrieved):
        if doc_id in relevant:
            return 1.0 / (i + 1)
    return 0.0