from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import time

from app.schemas import RAGRequest, RAGResponse, SearchResult
from app.services.rag_service import rag_service
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from app.database import get_db
from app.models import Document

router = APIRouter(prefix="/api/v1/rag", tags=["rag"])

@router.post("/generate", response_model=RAGResponse)
async def generate_rag_response(request: RAGRequest, db: Session = Depends(get_db)):
    # Step 1: Retrieve relevant documents
    query_embedding = embedding_service.encode([request.query])[0]
    indices, scores = faiss_service.search(query_embedding, request.top_k)
    
    documents = db.query(Document).filter(Document.id.in_(indices.tolist())).all()
    
    sources = []
    for idx, score in zip(indices, scores):
        doc = next((d for d in documents if d.id == idx), None)
        if doc:
            sources.append(SearchResult(
                id=doc.id,
                title=doc.title,
                content=doc.content[:500],
                similarity_score=float(1 - score),
                category=doc.category
            ))
    
    # Step 2: Generate answer using Gemini
    context = "\n\n".join([f"Source {i+1}: {doc.content}" for i, doc in enumerate(documents)])
    answer = rag_service.generate_answer(request.query, context)
    
    return RAGResponse(
        query=request.query,
        answer=answer,
        sources=sources
    )