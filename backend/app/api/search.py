from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import time

from app.schemas import SearchRequest, SearchResponse, SearchResult
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from app.services.tfidf_service import tfidf_service
from app.database import get_db
from app.models import QueryLog

router = APIRouter(prefix="/api/v1/search", tags=["search"])

@router.post("/semantic", response_model=SearchResponse)
async def semantic_search(request: SearchRequest, db: Session = Depends(get_db)):
    start_time = time.time()
    
    query_embedding = embedding_service.encode([request.query])[0]
    indices, scores = faiss_service.search(query_embedding, request.top_k)
    
    from app.models import Document
    documents = db.query(Document).filter(Document.id.in_(indices.tolist())).all()
    
    results = []
    for idx, score in zip(indices, scores):
        doc = next((d for d in documents if d.id == idx), None)
        if doc:
            # Convert L2 distance to similarity score (0-1, higher = more similar)
            similarity = 1 / (1 + score)
            results.append(SearchResult(
                id=doc.id,
                title=doc.title,
                content=doc.content[:500],
                similarity_score=similarity,
                category=doc.category
            ))
    
    response_time = (time.time() - start_time) * 1000
    
    log = QueryLog(
        query_text=request.query,
        search_type="semantic",
        relevance_score=results[0].similarity_score if results else 0,
        retrieved_doc_ids=[r.id for r in results],
        response_time_ms=response_time
    )
    db.add(log)
    db.commit()
    
    return SearchResponse(
        query=request.query,
        results=results,
        search_type="semantic",
        response_time_ms=response_time
    )

@router.post("/tfidf", response_model=SearchResponse)
async def tfidf_search(request: SearchRequest, db: Session = Depends(get_db)):
    start_time = time.time()
    
    indices, scores = tfidf_service.search(request.query, request.top_k)
    
    from app.models import Document
    documents = db.query(Document).filter(Document.id.in_(indices)).all()
    
    results = []
    for idx, score in zip(indices, scores):
        doc = next((d for d in documents if d.id == idx), None)
        if doc:
            results.append(SearchResult(
                id=doc.id,
                title=doc.title,
                content=doc.content[:500],
                similarity_score=float(score),
                category=doc.category
            ))
    
    response_time = (time.time() - start_time) * 1000
    
    log = QueryLog(
        query_text=request.query,
        search_type="tfidf",
        relevance_score=results[0].similarity_score if results else 0,
        retrieved_doc_ids=[r.id for r in results],
        response_time_ms=response_time
    )
    db.add(log)
    db.commit()
    
    return SearchResponse(
        query=request.query,
        results=results,
        search_type="tfidf",
        response_time_ms=response_time
    )