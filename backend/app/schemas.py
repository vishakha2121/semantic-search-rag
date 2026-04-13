from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 10

class SearchResult(BaseModel):
    id: int
    title: str
    content: str
    similarity_score: float
    category: str

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
    search_type: str
    response_time_ms: float

class RAGRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5

class RAGResponse(BaseModel):
    query: str
    answer: str
    sources: List[SearchResult]

class DocumentCreate(BaseModel):
    title: str
    content: str
    category: Optional[str] = "general"
    metadata: Optional[Dict[str, Any]] = {}

class DocumentResponse(BaseModel):
    id: int
    title: str
    content: str
    category: str
    created_at: datetime

class EvaluationResponse(BaseModel):
    method: str
    map_score: float
    ndcg_score: float
    recall_at_10: float
    precision_at_10: float
    improvement_percentage: Optional[float] = None