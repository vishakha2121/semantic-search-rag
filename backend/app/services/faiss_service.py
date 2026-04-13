import faiss
import numpy as np
from typing import List, Tuple
import os

from app.config import config

class FAISSService:
    def __init__(self):
        self.index = None
        self.doc_ids = []
        self.dimension = config.EMBEDDING_DIM
        self.load_or_create_index()
    
    def load_or_create_index(self):
        """Load existing index or create new one"""
        if os.path.exists(config.FAISS_INDEX_PATH):
            print(f"Loading FAISS index from {config.FAISS_INDEX_PATH}")
            self.index = faiss.read_index(config.FAISS_INDEX_PATH)
            # Note: doc_ids need to be loaded separately
        else:
            print("Creating new FAISS index")
            self.index = faiss.IndexFlatL2(self.dimension)
    
    def add_embeddings(self, embeddings: np.ndarray, ids: List[int]):
        """Add embeddings to index"""
        if len(embeddings.shape) == 1:
            embeddings = embeddings.reshape(1, -1)
        
        self.index.add(embeddings)
        self.doc_ids.extend(ids)
        self.save_index()
    
    def search(self, query_embedding: np.ndarray, k: int = 10) -> Tuple[np.ndarray, np.ndarray]:
        """Search for similar vectors"""
        if len(query_embedding.shape) == 1:
            query_embedding = query_embedding.reshape(1, -1)
        
        distances, indices = self.index.search(query_embedding, k)
        return indices[0], distances[0]
    
    def save_index(self):
        """Save FAISS index to disk"""
        os.makedirs(os.path.dirname(config.FAISS_INDEX_PATH), exist_ok=True)
        faiss.write_index(self.index, config.FAISS_INDEX_PATH)
        
        # Save doc_ids separately
        ids_path = config.FAISS_INDEX_PATH.replace('.faiss', '_ids.npy')
        np.save(ids_path, np.array(self.doc_ids))
    
    def rebuild_index(self, embeddings: np.ndarray, ids: List[int]):
        """Rebuild entire index"""
        self.index = faiss.IndexFlatL2(self.dimension)
        self.add_embeddings(embeddings, ids)

# Singleton instance
faiss_service = FAISSService()