from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from typing import List, Tuple
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Document

class TFIDFService:
    def __init__(self):
        self.vectorizer = None
        self.tfidf_matrix = None
        self.doc_ids = []
        self.build_index()
    
    def build_index(self):
        """Build TF-IDF index from all documents"""
        db = SessionLocal()
        try:
            documents = db.query(Document).all()
            if not documents:
                print("No documents found for TF-IDF index")
                return
            
            texts = [doc.content for doc in documents]
            self.doc_ids = [doc.id for doc in documents]
            
            self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
            self.tfidf_matrix = self.vectorizer.fit_transform(texts)
            print(f"TF-IDF index built with {len(texts)} documents")
        finally:
            db.close()
    
    def search(self, query: str, k: int = 10) -> Tuple[List[int], List[float]]:
        """Search using TF-IDF similarity"""
        if not self.vectorizer:
            self.build_index()
        
        # Transform query
        query_vector = self.vectorizer.transform([query])
        
        # Calculate similarities
        similarities = cosine_similarity(query_vector, self.tfidf_matrix).flatten()
        
        # Get top-k indices
        top_indices = np.argsort(similarities)[::-1][:k]
        
        result_ids = [self.doc_ids[i] for i in top_indices]
        result_scores = [similarities[i] for i in top_indices]
        
        return result_ids, result_scores

# Singleton instance
tfidf_service = TFIDFService()