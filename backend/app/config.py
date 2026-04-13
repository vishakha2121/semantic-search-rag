import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./semantic_search.db")
    FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "app/data/faiss_indexes/index.faiss")
    EMBEDDINGS_PATH = os.getenv("EMBEDDINGS_PATH", "app/data/embeddings/doc_embeddings.npy")
    DOCS_PATH = os.getenv("DOCS_PATH", "app/data/raw_documents/")
    
    # ✅ CPU-friendly, small model (45MB instead of 90MB)
    EMBEDDING_MODEL = "paraphrase-MiniLM-L3-v2"   # Changed from all-MiniLM-L6-v2
    EMBEDDING_DIM = 384
    
    # Search configuration
    TOP_K = 10
    
    # RAG configuration
    RAG_TEMPERATURE = 0.7
    RAG_MAX_TOKENS = 500

config = Config()