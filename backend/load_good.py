import pandas as pd
import faiss
import numpy as np
from app.database import SessionLocal, engine, Base
from app.models import Document
from app.services.embedding_service import embedding_service
from app.config import config

# 1. Recreate database tables (fresh start)
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

# 2. Load CSV
df = pd.read_csv("app/data/raw_documents/good_docs.csv")
db = SessionLocal()

# 3. Insert documents
docs = []
for _, row in df.iterrows():
    doc = Document(title=row["title"], content=row["content"], category=row["category"])
    docs.append(doc)
db.add_all(docs)
db.commit()
for doc in docs:
    db.refresh(doc)

# 4. Generate embeddings
contents = [doc.content for doc in docs]
embeddings = embedding_service.encode(contents)  # shape (N, 384)
embeddings = embeddings.astype('float32')

# 5. Create FRESH FAISS index and add embeddings
dimension = config.EMBEDDING_DIM
index = faiss.IndexFlatL2(dimension)      # L2 distance
index.add(embeddings)

# 6. Save index and document IDs
faiss.write_index(index, config.FAISS_INDEX_PATH)
ids_path = config.FAISS_INDEX_PATH.replace('.faiss', '_ids.npy')
np.save(ids_path, np.array([doc.id for doc in docs]))

print(f"✅ Loaded {len(docs)} documents into FAISS index (dim={dimension})")
db.close()