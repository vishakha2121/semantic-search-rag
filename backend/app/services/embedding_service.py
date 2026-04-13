from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
import os
from app.config import config

class EmbeddingService:
    def __init__(self):
        self.model = None
        self.load_model()
    
    def load_model(self):
        """Load sentence transformer model (CPU-friendly, small model)"""
        print(f"Loading embedding model: {config.EMBEDDING_MODEL}")
        # Use local cache if available, otherwise download
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)
        print("Model loaded successfully")
    
    def encode(self, texts: List[str], batch_size: int = 16) -> np.ndarray:
        """Convert texts to embeddings (batch size reduced for CPU)"""
        if not self.model:
            self.load_model()
        
        embeddings = self.model.encode(
            texts,
            batch_size=batch_size,
            show_progress_bar=True,
            convert_to_numpy=True
        )
        return embeddings
    
    def save_embeddings(self, embeddings: np.ndarray, path: str):
        """Save embeddings to disk"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        np.save(path, embeddings)
    
    def load_embeddings(self, path: str) -> np.ndarray:
        """Load embeddings from disk"""
        return np.load(path)

# Singleton instance
embedding_service = EmbeddingService()