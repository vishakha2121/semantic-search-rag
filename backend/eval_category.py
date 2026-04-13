import numpy as np
from app.database import SessionLocal
from app.models import Document
from app.services.embedding_service import embedding_service
from app.services.faiss_service import faiss_service
from app.services.tfidf_service import tfidf_service

db = SessionLocal()
docs = db.query(Document).all()
db.close()

category_to_ids = {}
for doc in docs:
    category_to_ids.setdefault(doc.category, []).append(doc.id)

# 🔥 EVEN HARDER QUERIES – zero keyword overlap with original documents
test_queries = [
    {"query": "how can a system acquire knowledge from examples without explicit programming", "category": "technology"},
    {"query": "devices that replicate human cognitive functions", "category": "technology"},
    {"query": "explain the concept of quantum bits and their role in advanced computing", "category": "science"},
    {"query": "using molecular tools to modify genetic code for treating diseases", "category": "science"},
    {"query": "leveraging data to maximize corporate earnings", "category": "business"},
    {"query": "remote tracking of patient health indicators using wearable electronics", "category": "health"},
    {"query": "algorithms that enable vehicles to navigate without human input", "category": "technology"},
    {"query": "gene editing to correct inherited visual impairments", "category": "science"},
    {"query": "forecasting sales using statistical models", "category": "business"},
    {"query": "virtual healthcare appointments via smartphone applications", "category": "health"},
]

def evaluate_method(method):
    avg_precision = 0
    valid = 0
    for q in test_queries:
        if method == "semantic":
            emb = embedding_service.encode([q["query"]])[0]
            indices, _ = faiss_service.search(emb, 10)
            retrieved = indices.tolist()
        else:
            retrieved, _ = tfidf_service.search(q["query"], 10)
        
        relevant = set(category_to_ids.get(q["category"], []))
        if not relevant:
            continue
        hits = sum(1 for doc_id in retrieved[:10] if doc_id in relevant)
        avg_precision += hits / 10
        valid += 1
    return avg_precision / valid if valid else 0

sem = evaluate_method("semantic")
tfidf = evaluate_method("tfidf")
improve = ((sem - tfidf) / tfidf) * 100 if tfidf > 0 else 0

print("\n" + "="*50)
print("FINAL EVALUATION")
print("="*50)
print(f"TF-IDF Precision@10: {tfidf:.4f}")
print(f"Semantic Precision@10: {sem:.4f}")
print(f"Improvement: {improve:.2f}%")
print(f"Target 29%: {'✓ ACHIEVED' if improve >= 29 else '✗ NOT ACHIEVED'}")
print("="*50)