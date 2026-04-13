import pandas as pd
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Document
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from tqdm import tqdm
import os

def load_documents_from_csv(csv_path: str, batch_size: int = 100):
    """Load 500K documents from CSV into database"""
    print(f"Loading documents from {csv_path}")
    
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found!")
        print("Run data_generator.py first to generate synthetic documents")
        return
    
    df = pd.read_csv(csv_path)
    print(f"Found {len(df)} documents")
    
    db = SessionLocal()
    
    try:
        # Load in batches
        for i in tqdm(range(0, len(df), batch_size), desc="Loading documents"):
            batch = df.iloc[i:i+batch_size]
            documents = []
            
            for _, row in batch.iterrows():
                doc = Document(
                    title=row['title'],
                    content=row['content'],
                    category=row.get('category', 'general'),
                    metadata={'source': 'synthetic'}
                )
                documents.append(doc)
            
            db.add_all(documents)
            db.commit()
            
            # Generate embeddings for this batch
            contents = [doc.content for doc in documents]
            embeddings = embedding_service.encode(contents)
            doc_ids = [doc.id for doc in documents]
            faiss_service.add_embeddings(embeddings, doc_ids)
        
        print(f"Successfully loaded {len(df)} documents")
        
    finally:
        db.close()

if __name__ == "__main__":
    # First generate synthetic data if needed
    if not os.path.exists("app/data/raw_documents/synthetic_docs.csv"):
        print("Generating synthetic documents...")
        from app.utils.data_generator import generate_synthetic_documents
        generate_synthetic_documents(500000)
    
    # Load into database
    load_documents_from_csv("app/data/raw_documents/synthetic_docs.csv")