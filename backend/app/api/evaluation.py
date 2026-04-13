from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import numpy as np

from app.schemas import EvaluationResponse
from app.services.evaluation_service import evaluation_service
from app.database import get_db
from app.models import EvaluationResult

router = APIRouter(prefix="/api/v1/evaluation", tags=["evaluation"])

@router.get("/compare", response_model=dict)
async def compare_methods(db: Session = Depends(get_db)):
    # Load test queries (in production, load from file)
    test_queries = [
        {"query": "machine learning algorithms", "relevant_docs": [1, 2, 3]},
        {"query": "artificial intelligence applications", "relevant_docs": [4, 5, 6]},
        # Add 50+ queries for proper evaluation
    ]
    
    # Evaluate semantic search
    semantic_scores = evaluation_service.evaluate_method("semantic", test_queries)
    
    # Evaluate TF-IDF
    tfidf_scores = evaluation_service.evaluate_method("tfidf", test_queries)
    
    # Calculate improvement
    improvement = ((semantic_scores['map'] - tfidf_scores['map']) / tfidf_scores['map']) * 100
    
    # Save results
    for method, scores in [("semantic", semantic_scores), ("tfidf", tfidf_scores)]:
        result = EvaluationResult(
            method=method,
            map_score=scores['map'],
            ndcg_score=scores['ndcg'],
            recall_at_10=scores['recall'],
            precision_at_10=scores['precision']
        )
        db.add(result)
    db.commit()
    
    return {
        "semantic": semantic_scores,
        "tfidf": tfidf_scores,
        "improvement_percentage": round(improvement, 2),
        "target_achieved": improvement >= 29
    }

@router.post("/test-query")
async def test_single_query(query: str, relevant_doc_ids: List[int]):
    result = evaluation_service.evaluate_single_query(query, relevant_doc_ids)
    return result