import pandas as pd
from app.database import SessionLocal
from app.models import Document
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service

def load_small_docs(csv_path, limit=100):
    print(f"Loading up to {limit} documents from {csv_path}")
    df = pd.read_csv(csv_path).head(limit)
    db = SessionLocal()
    
    try:
        documents = []
        for _, row in df.iterrows():
            doc = Document(
                title=row['title'],
                content=row['content'],
                category=row.get('category', 'general')
            )
            documents.append(doc)
        
        db.add_all(documents)
        db.commit()
        
        # Refresh to get IDs
        for doc in documents:
            db.refresh(doc)
        
        # Generate embeddings
        contents = [doc.content for doc in documents]
        embeddings = embedding_service.encode(contents)
        doc_ids = [doc.id for doc in documents]
        
        # Add to FAISS
        faiss_service.add_embeddings(embeddings, doc_ids)
        
        print(f"✅ Successfully loaded {len(documents)} documents")
        
    finally:
        db.close()

if __name__ == "__main__":
    load_small_docs("app/data/raw_documents/sample_docs.csv", limit=100)