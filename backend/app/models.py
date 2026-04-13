from sqlalchemy import Column, Integer, String, Text, Float, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500))
    content = Column(Text)
    category = Column(String(100))
    doc_metadata = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class QueryLog(Base):
    __tablename__ = "query_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    query_text = Column(Text)
    search_type = Column(String(20))
    relevance_score = Column(Float)
    retrieved_doc_ids = Column(JSON, default=list)
    response_time_ms = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class EvaluationResult(Base):
    __tablename__ = "evaluation_results"
    
    id = Column(Integer, primary_key=True, index=True)
    method = Column(String(20))
    map_score = Column(Float)
    ndcg_score = Column(Float)
    recall_at_10 = Column(Float)
    precision_at_10 = Column(Float)
    evaluated_at = Column(DateTime(timezone=True), server_default=func.now())