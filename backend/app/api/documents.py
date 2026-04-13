from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import pandas as pd
import json

from app.schemas import DocumentCreate, DocumentResponse
from app.database import get_db
from app.models import Document
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])

@router.post("/upload", response_model=List[DocumentResponse])
async def upload_documents(file: UploadFile = File(...), db: Session = Depends(get_db)):
    # Read file
    if file.filename.endswith('.csv'):
        df = pd.read_csv(file.file)
    elif file.filename.endswith('.json'):
        data = json.load(file.file)
        df = pd.DataFrame(data)
    else:
        raise HTTPException(400, "Only CSV or JSON files allowed")
    
    documents = []
    for _, row in df.iterrows():
        doc = Document(
            title=row.get('title', 'Untitled'),
            content=row.get('content', ''),
            category=row.get('category', 'general'),
            metadata=json.loads(row.get('metadata', '{}')) if 'metadata' in row else {}
        )
        db.add(doc)
        db.flush()
        documents.append(doc)
    
    db.commit()
    
    # Update embeddings and FAISS index
    contents = [doc.content for doc in documents]
    embeddings = embedding_service.encode(contents)
    faiss_service.add_embeddings(embeddings, [doc.id for doc in documents])
    
    return documents

@router.get("/", response_model=List[DocumentResponse])
async def get_documents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    documents = db.query(Document).offset(skip).limit(limit).all()
    return documents

@router.delete("/{doc_id}")
async def delete_document(doc_id: int, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        raise HTTPException(404, "Document not found")
    
    db.delete(doc)
    db.commit()
    
    # Note: FAISS index update would require rebuilding
    return {"message": "Document deleted"}